from lab import delta
import unittest
class Tests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(delta(10,20,256,True,True),10)
    def test_wrap(self):
        self.assertEqual(delta(250,4,256,True,True),10)
    def test_unknown(self):
        self.assertIsNone(delta(250,4,256,False,True))
        self.assertIsNone(delta(10,20,256,True,False))
    def test_invalid(self):
        with self.assertRaises(ValueError): delta(256,0,256,True,True)

if __name__ == '__main__':
    unittest.main()
