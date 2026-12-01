import json, logging
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from tools import llm
from agents import sales, marketing, owner_approval, operations, decline

log = logging.getLogger("team")

class TeamState(TypedDict, total=False):
    message: str  # app writes; supervisor and agents read
    reply: str  # workers write; app reads
    order: dict  # sales writes; approval and operations read
    approved: bool  # owner approval writes; routing and operations read
    invoice: str  # operations writes; app reads
    post: str  # marketing writes; app reads
    done: list  # workers write; supervisor reads
    next: str  # supervisor writes; route reads

class Decision(BaseModel):
    next: Literal["marketing", "sales", "operations", "FINISH"]
    reason: str = Field(description="One short reason")

SUPERVISOR_PROMPT = """You manage the Knowledge Book Store team. Choose who works next.
- marketing: the OWNER asks for a post, offer or promotion text (messages starting "Owner:").
- sales: a CUSTOMER asks a question or wants to order.
- operations: a complete order exists (has_order is true) and hasn't been processed.
- FINISH: the request has been fully handled.
Each worker acts at most once per request."""

decider = llm.with_structured_output(Decision)

def supervisor(state: TeamState) -> dict:
    done = state.get("done", [])
    if "approved" in state or "operations" in done:
        nxt, why = "FINISH", "order handled"
    elif "marketing" in done:
        nxt, why = "FINISH", "post drafted"
    elif "sales" in done:
        nxt, why = ("operations", "complete order requires owner approval") if state.get("order") else ("FINISH", "customer answered")
    elif state["message"].strip().lower().startswith("owner:"):
        nxt, why = "marketing", "owner draft request"
    else:
        nxt, why = "sales", "customer request"
    log.info("supervisor -> %s (%s)", nxt, why)
    return {"next": nxt}

def route(state: TeamState) -> str:
    return state["next"]

def after_approval(state: TeamState) -> str:
    return "operations" if state["approved"] else "decline"

builder = StateGraph(TeamState)
for name, fn in [("supervisor", supervisor), ("sales", sales), ("marketing", marketing),
                 ("owner_approval", owner_approval), ("operations", operations), ("decline", decline)]:
    builder.add_node(name, fn)
builder.add_edge(START, "supervisor")
builder.add_conditional_edges("supervisor", route, {
    "sales": "sales", "marketing": "marketing",
    "operations": "owner_approval",               # operations ALWAYS goes through the owner
    "FINISH": END})
builder.add_conditional_edges("owner_approval", after_approval,
                              {"operations": "operations", "decline": "decline"})
for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")         # everyone reports back
graph = builder.compile(checkpointer=InMemorySaver())
