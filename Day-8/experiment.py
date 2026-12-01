"""Isolated recursion demonstration: no real orders or API calls."""
import logging
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError
from typing_extensions import TypedDict

class State(TypedDict):
    message: str
    done: list[str]

logging.basicConfig(level=logging.INFO,format='%(asctime)s %(message)s',handlers=[logging.FileHandler('team.log'),logging.StreamHandler()])
log=logging.getLogger('team')
def supervisor(state):
    # Simulate an LLM repeatedly choosing sales after a complete order.
    log.info('BROKEN supervisor -> sales (simulated repeated model decision)')
    return {}
def sales(state):
    log.info('BROKEN sales: order recognized, no write performed')
    return {'done':state['done']+['sales']}
b=StateGraph(State)
b.add_node('supervisor',supervisor); b.add_node('sales',sales)
b.add_edge(START,'supervisor'); b.add_edge('supervisor','sales'); b.add_edge('sales','supervisor')
try:
    b.compile().invoke({'message':'Order 6 rule books for Ravi, 24 Dec','done':[]},{'recursion_limit':6})
except GraphRecursionError:
    log.info('BROKEN GraphRecursionError: recursion limit 6 reached')
    print('Recursion limit reached; no order was saved.')
