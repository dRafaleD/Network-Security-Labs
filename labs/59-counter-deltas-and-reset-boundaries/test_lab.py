import unittest
from counter_review import interval

class CounterTests(unittest.TestCase):
    def test_observed(self):
        self.assertEqual(interval((0,100,"A"),(5,150,"A")),("observed",50))
        self.assertEqual(interval((0,100,"A"),(10,100,"A")),("observed",0))
    def test_reset(self):
        self.assertEqual(interval((0,100,"A"),(5,150,"B")),("reset_or_discontinuity",None))
        self.assertEqual(interval((0,100,"A"),(5,3,"A")),("reset_or_discontinuity",None))
    def test_gap(self):
        self.assertEqual(interval((0,0,"A"),(11,100,"A")),("gap",None))
    def test_bad_time(self):
        with self.assertRaises(ValueError):
            interval((5,0,"A"),(5,1,"A"))

if __name__ == "__main__":
    unittest.main()
