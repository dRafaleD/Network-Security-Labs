import unittest
from lab import review_delta

class Tests(unittest.TestCase):
    def test_unique_wrap(self):
        self.assertEqual(review_delta(250,4,256,1000,20,True),("unique",10))
    def test_ambiguous(self):
        self.assertEqual(review_delta(250,4,256,1000,266,True),("ambiguous",None))
    def test_inconsistent(self):
        self.assertEqual(review_delta(250,4,256,1000,9,True),("inconsistent",None))
    def test_reset(self):
        self.assertEqual(review_delta(250,4,256,1000,20,False),("unknown_generation",None))
    def test_round_up(self):
        self.assertEqual(review_delta(0,1,256,1,1,True),("unique",1))
    def test_invalid(self):
        with self.assertRaises(ValueError):
            review_delta(256,0,256,1000,20,True)

if __name__ == "__main__":
    unittest.main()
