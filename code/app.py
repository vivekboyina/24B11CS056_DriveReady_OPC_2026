from uuid import uuid4

from langgraph.types import Command
from graph import graph


def main():
    print("Knowledge Book Store | 'new' starts a separate customer chat. 'quit' exits.")
    config = {"configurable": {"thread_id": uuid4().hex}}
    while True:
        msg = input("\nCustomer: ").strip()
        if msg.lower() == "quit":
            return
        if msg.lower() == "new":
            config = {"configurable": {"thread_id": uuid4().hex}}
            print("New customer chat.")
            continue
        result = graph.invoke({"message": msg}, config)
        if result.get("__interrupt__"):
            request = result["__interrupt__"][0].value
            order = request["order"]
            print(f"Owner review ({request['action']}): {order['name']} | "
                  f"{order['qty']} x {order['item']} | {order['date']} | Rs {request['total']}")
            answer = input("Owner only — approve? [yes/no]: ").strip().lower()
            while answer not in {"yes", "y", "no", "n"}:
                answer = input("Enter yes or no: ").strip().lower()
            result = graph.invoke(Command(resume=answer), config)
        print("Bot:", result["reply"])


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nChat closed.")
