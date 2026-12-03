import unittest
from solution import part2
import os

class TestPart2(unittest.TestCase):
    def test_1_square(self):
        for entry in os.scandir("testcases/part2/1_square"):
            self.assertEqual(part2(entry.path), 1)

    def test_5_squares(self):
        for entry in os.scandir("testcases/part2/5_squares"):
            self.assertEqual(part2(entry.path), 5)

    def test_6_squares(self):
        for entry in os.scandir("testcases/part2/6_squares"):
            self.assertEqual(part2(entry.path), 6)

    def test_196_squares(self):
        for entry in os.scandir("testcases/part2/196_squares"):
            self.assertEqual(part2(entry.path), 196)

if __name__ == '__main__':
    unittest.main()