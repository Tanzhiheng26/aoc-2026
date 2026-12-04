import unittest
from solution import part1
import os

class TestPart1(unittest.TestCase):
    def test(self):
        self.assertEqual(part1("testcases/barcode1.txt"), 3)
        self.assertEqual(part1("testcases/barcode2.txt"), 2)
        self.assertEqual(part1("testcases/barcode3.txt"), 5)
        self.assertEqual(part1("testcases/barcode4.txt"), 4)
        self.assertEqual(part1("testcases/barcode5.txt"), 1)
        self.assertEqual(part1("testcases/barcode6.txt"), 1)
    
if __name__ == '__main__':
    unittest.main()