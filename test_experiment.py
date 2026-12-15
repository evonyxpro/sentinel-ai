import unittest
from experiment import *
class TestSentinel(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(dataset(1,20),dataset(1,20))
    def test_aggregation(self):
        c=dataset(2,30)
        self.assertEqual(federate([c],1),train([0.0]*4,c,5))
    def test_metrics(self):
        for m in experiment().values():
            for v in m.values(): self.assertTrue(0<=v<=1)
