import csv
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from langchain_core.messages import AIMessage
from langgraph.types import Command
from graph import Turn, answer_faq, build_graph
from tools import Order, get_price, is_open, save_order


class Workflow(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "orders.csv"
        self.parser = Mock()
        self.faq = Mock(return_value="Open 10 am to 5 pm on Sunday.")
        self.graph = build_graph(self.parser, self.faq, self.path)
        self.config = {"configurable": {"thread_id": "customer-a"}}
        self.details = dict(name="Vivek", item="rule book", qty=6, date="Friday")

    def turn(self, intent, **fields):
        self.parser.return_value = Turn(intent=intent, **fields)
        return self.graph.invoke({"message": "customer turn"}, self.config)

    def resume(self, decision):
        return self.graph.invoke(Command(resume=decision), self.config)

    def rows(self):
        with self.path.open(newline="") as f:
            return list(csv.DictReader(f))

    def test_approved_create_and_update(self):
        result = self.turn("order", **self.details)
        self.assertEqual(result["__interrupt__"][0].value["total"], 250)
        self.assertFalse(self.path.exists())
        self.resume("yes")
        before = self.path.read_bytes()
        result = self.turn("update", qty=12)
        self.assertEqual(result["__interrupt__"][0].value["total"], 500)
        self.assertEqual(before, self.path.read_bytes())
        self.resume("y")
        row, = self.rows()
        self.assertEqual((row["qty"], row["total"]), ("12", "500"))

    def test_decline_and_invalid_decision(self):
        for decision in ["no", "yes please", True]:
            self.turn("order", **self.details)
            self.assertIn("declined", self.resume(decision)["reply"])
            self.assertFalse(self.path.exists())

    def test_rejected_update_preserves_file_and_order(self):
        self.turn("order", **self.details)
        self.resume("yes")
        before = self.path.read_bytes()
        self.turn("update", qty=9)
        self.resume("no")
        self.assertEqual(before, self.path.read_bytes())
        self.assertEqual(self.turn("update", date="Saturday")["proposal"]["order"]["qty"], 6)

    def test_missing_invalid_and_followup(self):
        for fields in [dict(name=" "), dict(item="cake", qty=0), dict(name="Vivek", date="Friday")]:
            self.assertNotIn("__interrupt__", self.turn("order", **fields))
        self.assertFalse(self.path.exists())
        self.assertIn("__interrupt__", self.turn("order", item="pencil", qty=3))

    def test_thread_isolation_and_faq(self):
        self.turn("order", **self.details)
        self.resume("yes")
        self.config = {"configurable": {"thread_id": "customer-b"}}
        self.assertIn("no confirmed order", self.turn("update", qty=4)["reply"])
        self.assertIn("Sunday", self.turn("faq")["reply"])
        self.assertEqual(len(self.rows()), 1)

    def test_legacy_file_and_replay(self):
        self.path.write_text("name,item,qty,date,eggless,total\nR,cupcake,1,Fri,False,80\n")
        self.turn("order", **self.details)
        p = self.resume("yes")["last"]
        before = self.path.read_bytes()
        save_order(Order(**self.details), p["order_id"], p["change_id"], None, self.path)
        self.assertEqual(before, self.path.read_bytes())
        self.assertEqual(self.rows()[0]["item"], "cupcake")

    def test_errors_and_empty_input(self):
        self.parser.side_effect = RuntimeError()
        self.assertIn("try again", self.turn("order")["reply"])
        self.graph.invoke({"message": " "}, self.config)
        self.assertEqual(self.parser.call_count, 1)
        self.parser.side_effect = None
        self.path.write_text("unknown header\n")
        self.turn("order", **self.details)
        self.assertIn("Could not save", self.resume("yes")["reply"])
        self.assertEqual(self.path.read_text(), "unknown header\n")

    def test_day6_read_tools(self):
        self.assertEqual(get_price("rule book", 12), 500)
        self.assertEqual(get_price("pencil", 5), 25)
        self.assertEqual(is_open("Sunday"), "10 am to 5 pm")
        with patch("graph.model") as llm:
            agent = llm.return_value.bind_tools.return_value
            calls = [dict(name="get_price", args={"item": "rule book", "qty": 6}, id="price"),
                     dict(name="is_open", args={"day": "Sunday"}, id="hours")]
            agent.invoke.side_effect = [AIMessage(content="", tool_calls=calls),
                                        AIMessage(content="Rs 250, Sunday 10 am to 5 pm.")]
            self.assertIn("250", answer_faq({"message": "price and hours?"}))
            messages = agent.invoke.call_args.args[0]
            self.assertEqual([m["content"] for m in messages[-2:]], ["250", "10 am to 5 pm"])


@unittest.skipUnless(os.getenv("RUN_LIVE_FAQ") == "1", "opt-in Groq integration test")
class LiveFaq(unittest.TestCase):
    def test_csv_questions(self):
        graph = build_graph()
        with Path(__file__).with_name("test.csv").open() as source:
            for i, row in enumerate(csv.DictReader(source)):
                with self.subTest(question=row["question"]):
                    reply = graph.invoke({"message": row["question"]},
                                         {"configurable": {"thread_id": str(i)}})["reply"]
                    self.assertIn(row["must_include"].lower(), " ".join(reply.lower().split()))
