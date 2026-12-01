import json
from functools import lru_cache
from typing import Literal, TypedDict
from uuid import uuid4

from dotenv import load_dotenv
from langchain_core.tools import StructuredTool
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import interrupt
from pydantic import BaseModel, StrictInt, ValidationError

from tools import DATA, MENU, Order, get_price, is_open, save_order


class Turn(BaseModel):
    intent: Literal["order", "update", "faq", "other", "cancel"]
    name: str | None = None
    item: str | None = None
    qty: StrictInt | None = None
    date: str | None = None
    policy: Literal["delivery_area", "notice", "general"] = "general"
    language: Literal["English", "Telugu"] = "English"
    reply: str = ""


class BookstoreState(TypedDict, total=False):
    message: str
    history: list
    draft: dict
    action: str
    proposal: dict
    last: dict
    approved: bool
    reply: str


@lru_cache
def model():
    load_dotenv()
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=2)


def interpret(state):
    prompt = """You are Sales & Support for Knowledge Book Store. Classify this customer turn.
order = buy, update = change a confirmed order, faq = prices, hours or policies,
Timing, availability and delivery feasibility questions are FAQs. Set policy to
delivery_area for questions about delivery coverage or locations and notice for questions
about lead time or same-day availability. Otherwise use general. Set language to match the user. Route to order when the customer requests an actual purchase.
cancel = discard an unfinished draft, other = greeting or unrelated.
For follow-up details continue the unfinished action. Extract only supplied fields.
Use history to resolve explicit references. Never infer quantity, name or date.
Normalize known items to white book, rule book, pencil. Preserve unknown items literally.
Use null for omitted fields. For other, give a short helpful reply in English or Telugu
matching the customer. Never claim to have saved, approved or changed an order."""
    context = {k: state.get(k) for k in ("history", "draft", "action", "message")}
    return model().with_structured_output(Turn, method="function_calling").invoke(
        [("system", prompt), ("human", json.dumps(context, ensure_ascii=False))])


def answer_faq(state):
    prompt = """Answer as Knowledge Book Store in under 60 words, matching English or Telugu.
Use get_price for prices, is_open for hours. Catalog: white book, rule book, pencil.
Buy 5 rule books and get 1 free. Orders need 24 hours' notice. We call before delivery.
Mention 24 hours for same-day requests. Never promise delivery times.
For unknown facts say "I'll check with the owner." Never claim to have changed an order."""
    messages = [("system", prompt), *state.get("history", []), ("human", state["message"])]
    tools = {fn.__name__: StructuredTool.from_function(fn) for fn in (get_price, is_open)}
    agent = model().bind_tools(list(tools.values()))
    for _ in range(4):
        answer = agent.invoke(messages)
        if not answer.tool_calls:
            return answer.content or "I'll check with the owner."
        messages.append(answer)
        for call in answer.tool_calls:
            try:
                value = tools[call["name"]].invoke(call["args"])
            except (KeyError, ValidationError, TypeError, ValueError):
                value = "Invalid lookup. Ask for a valid catalog item, quantity or day."
            messages.append({"role": "tool", "content": str(value), "tool_call_id": call["id"]})
    return "I'll check with the owner."


def build_graph(parser=interpret, faq=answer_faq, path=DATA):
    def sales(state):
        reset = {"approved": False, "proposal": {}}
        if not state["message"].strip():
            return {**reset, "reply": "Please enter a question or order."}
        try:
            turn = Turn.model_validate(parser(state))
            if turn.intent == "faq":
                if turn.policy == "delivery_area":
                    reply = ("డెలివరీ పరిధి గురించి యజమానిని అడిగి చెబుతాను."
                             if turn.language == "Telugu" else "I'll check with the owner about delivery to your area.")
                    return {**reset, "reply": reply}
                if turn.policy == "notice":
                    reply = ("ఆర్డర్ కోసం 24 గంటల ముందు తెలియజేయండి."
                             if turn.language == "Telugu" else "Orders need 24 hours' notice. We'll call before delivery.")
                    return {**reset, "reply": reply}
                return {**reset, "reply": faq(state)}
        except Exception:
            return {**reset, "reply": "I couldn't process that message. Please try again."}
        if turn.intent == "other":
            return {**reset, "reply": turn.reply or "Welcome to Knowledge Book Store!"}
        if turn.intent == "cancel":
            return {**reset, "draft": {}, "action": "", "reply": "Draft cleared."}
        last = state.get("last", {})
        if turn.intent == "update" and not last:
            return {**reset, "reply": "There is no confirmed order in this chat to update."}
        base = last["order"] if turn.intent == "update" else {}
        draft = dict(state["draft"] if state.get("action") == turn.intent else base)
        draft.update(turn.model_dump(include=set(Order.model_fields), exclude_none=True))
        pending = {**reset, "draft": draft, "action": turn.intent}
        try:
            order = Order.model_validate(draft)
        except ValidationError as exc:
            fields = ", ".join(str(e["loc"][0]) for e in exc.errors())
            return {**pending, "reply": f"Please provide a valid {fields}. Items: {', '.join(MENU)}. Quantity must be positive."}
        if turn.intent == "update" and order.model_dump() == base:
            return {**pending, "reply": "What would you like to change about the order?"}
        update = turn.intent == "update"
        proposal = {"action": turn.intent, "order": order.model_dump(),
                    "total": get_price(order.item, order.qty),
                    "order_id": last["order_id"] if update else uuid4().hex,
                    "previous": last["change_id"] if update else None, "change_id": uuid4().hex}
        return {**pending, "proposal": proposal, "reply": "Awaiting owner approval."}

    def owner_approval(state):
        p = state["proposal"]
        decision = interrupt({k: p[k] for k in ("action", "order_id", "order", "total")})
        return {"approved": isinstance(decision, str) and decision.strip().lower() in ("yes", "y")}

    def operations(state):
        p = state["proposal"]
        order = Order.model_validate(p["order"])
        try:
            save_order(order, p["order_id"], p["change_id"], p["previous"], path)
        except (OSError, ValueError, TimeoutError) as exc:
            return {"reply": f"Could not save the order ({type(exc).__name__}). Please check the orders file and retry."}
        verb = "Updated" if p["action"] == "update" else "Confirmed"
        return {"last": p, "reply": f"{verb}, {order.name}! {order.qty} x {order.item} for {order.date}, Rs {p['total']}."}

    def finish(state):
        turns = [*state.get("history", []), ("human", state["message"]), ("ai", state["reply"])]
        result = {"history": turns[-16:]}
        if state.get("proposal"):
            result.update(draft={}, action="", proposal={}, approved=False)
        return result

    builder = StateGraph(BookstoreState)
    builder.add_node("sales", sales)
    builder.add_node("owner_approval", owner_approval)
    builder.add_node("operations", operations)
    builder.add_node("decline", lambda s: {"reply": "Owner declined. No order changes were made."})
    builder.add_node("finish", finish)
    builder.add_edge(START, "sales")
    builder.add_conditional_edges("sales", lambda s: "owner_approval" if s["proposal"] else "finish")
    builder.add_conditional_edges("owner_approval", lambda s: "operations" if s["approved"] else "decline")
    for node in ("decline", "operations"):
        builder.add_edge(node, "finish")
    builder.add_edge("finish", END)
    return builder.compile(checkpointer=InMemorySaver())


graph = build_graph()
