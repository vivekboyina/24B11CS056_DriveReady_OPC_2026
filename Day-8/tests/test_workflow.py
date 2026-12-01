import unittest
import os
from unittest.mock import patch, Mock
from tempfile import TemporaryDirectory
from pathlib import Path
from uuid import uuid4
os.environ.setdefault('GROQ_API_KEY','offline-test-key')
from langgraph.types import Command
from langgraph.errors import GraphRecursionError
from agents import OrderCheck, Order, operations
from tools import calculate_total, save_order
from team import graph

class Workflow(unittest.TestCase):
    def setUp(self):
        folder=TemporaryDirectory(); self.addCleanup(folder.cleanup)
        self.path=Path(folder.name)/'orders.csv'
        self.config={'configurable':{'thread_id':str(uuid4())},'recursion_limit':15}
        self.order=Order(name='Ravi',item='rule book',qty=6,date='24 Dec')
        self.sales=patch('agents.sales_agent.invoke',return_value={'messages':[Mock(content='Owner will confirm.')] }).start()
        self.check=patch('agents.checker.invoke',return_value=OrderCheck(complete=True,order=self.order)).start()
        self.writer=patch('agents.save_order',side_effect=lambda o:save_order(o,self.path)).start()
        self.addCleanup(patch.stopall)
    def run_message(self,msg):
        return graph.invoke({'message':msg,'done':[]},self.config)
    def resume(self,answer):
        return graph.invoke(Command(resume=answer),self.config)
    def test_faq(self):
        self.check.return_value=OrderCheck(complete=False)
        result=self.run_message('Do you deliver?')
        self.assertNotIn('__interrupt__',result); self.assertFalse(self.path.exists())
        self.assertEqual(result['done'],['sales'])
    def test_approve(self):
        result=self.run_message('I am Ravi, order 6 rule books for 24 Dec')
        self.assertEqual(result['__interrupt__'][0].value['order']['total'],250)
        self.assertFalse(self.path.exists())
        result=self.resume('yes'); self.assertIn('Rs 250',result['invoice'])
        self.assertIn('Ravi,rule book,6,24 Dec,250',self.path.read_text())
        self.writer.assert_called_once()
    def test_decline(self):
        save_order(dict(name='Existing',item='pencil',qty=1,date='Friday',total=5),self.path)
        before=self.path.read_bytes()
        self.run_message('I am Ravi, order 6 rule books for 24 Dec'); self.resume('no')
        self.assertEqual(before,self.path.read_bytes()); self.writer.assert_not_called()
    def test_marketing(self):
        with patch('agents.llm.invoke',return_value=Mock(content='Find your next book!')):
            result=self.run_message('Owner: write a Diwali post for our books')
        self.assertEqual(result['done'],['marketing']); self.assertIn('Draft post',result['reply'])
        self.writer.assert_not_called()
    def test_logs(self):
        with self.assertLogs('team',level='INFO') as logs:
            self.run_message('I am Ravi, order 6 rule books for 24 Dec'); self.resume('yes')
        joined=' '.join(logs.output)
        for entry in ('supervisor -> sales','supervisor -> operations','owner_approval','operations:','supervisor -> FINISH'):
            self.assertIn(entry,joined)
    def test_guard_and_price(self):
        self.assertEqual(calculate_total('rule book',12),500)
        self.assertEqual(calculate_total('pencil',5),25)
        with self.assertRaises(ValueError): operations({'order':{}})
        with self.assertRaises(ValueError): calculate_total('pencil',0)
    def test_incomplete(self):
        self.check.return_value=OrderCheck(complete=False)
        self.assertNotIn('__interrupt__',self.run_message('Order a rule book'))
        self.writer.assert_not_called()
