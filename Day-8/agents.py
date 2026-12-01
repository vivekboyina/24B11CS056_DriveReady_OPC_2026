import logging
from typing import Literal, Optional
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt
from tools import llm, calculate_total, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")

class Order(BaseModel):
    name: str = Field(min_length=1, description="Customer's first name")
    item: Literal["rule book", "white book", "pencil"] = Field(description="Menu item")
    qty: int = Field(description="How many", ge=1)
    date: str = Field(min_length=1, description="Pickup date as the customer said it")

class OrderCheck(BaseModel):
    complete: bool = Field(description="True only for an explicit new order request where name, item, quantity and pickup date are ALL explicitly given")
    order: Optional[Order] = Field(default=None, description="Fill only when complete is true")

SALES_PROMPT = """You are Sales & Support for Knowledge Book Store.
Use get_price, is_open and search_faq; never guess. If the customer wants to order,
make sure you have name, item, quantity, pickup date; ask for anything missing.
When an order is complete, tell them the total and that the owner will confirm it. Under 60 words."""

sales_agent = create_agent(model=llm, tools=[get_price, is_open, search_faq], system_prompt=SALES_PROMPT)
checker = llm.with_structured_output(OrderCheck)

def sales(state: dict) -> dict:
    result = sales_agent.invoke({"messages": [{"role": "user", "content": state["message"]}]})
    update = {"reply": result["messages"][-1].content, "done": state.get("done", []) + ["sales"]}
    check = checker.invoke([("system", "Extract only explicit new order requests. Never infer missing fields or treat questions or changes to existing orders as new orders."), ("human", state["message"])])
    if check.complete and check.order:
        o = check.order.model_dump()
        o["total"] = calculate_total(o["item"], o["qty"])
        update["order"] = o
    log.info("sales: complete=%s", bool(update.get("order")))
    return update

def marketing(state: dict) -> dict:
    post = llm.invoke([
        ("system", "You write short, warm Instagram posts for Knowledge Book Store. "
                   "Under 40 words. Never invent prices or offers the owner didn't give."),
        ("human", state["message"])]).content
    log.info("marketing: draft post written")
    return {"post": post, "reply": "Draft post for you to review:\n" + post,
            "done": state.get("done", []) + ["marketing"]}

def owner_approval(state: dict) -> dict:
    decision = interrupt({"question": "Approve this order?", "order": state["order"]})
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}

def operations(state: dict) -> dict:
    if state.get("approved") is not True or "operations" in state.get("done", []):
        raise ValueError("Order requires approval and must not already be processed")
    o = state["order"]
    save_order(o)
    invoice = (f"INVOICE · Knowledge Book Store\n{o['name']} · {o['qty']} x {o['item']}"
               f" · pickup {o['date']}\nTotal: Rs {o['total']}")
    log.info("operations: saved and invoiced Rs %s", o["total"])
    return {"invoice": invoice, "reply": f"Confirmed, {o['name']}!\n{invoice}",
            "done": state.get("done", []) + ["operations"]}

def decline(state: dict) -> dict:
    log.info("decline: owner said no")
    return {"reply": "Sorry, we can't confirm this order right now. The owner will contact you shortly."}