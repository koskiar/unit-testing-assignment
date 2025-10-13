import unittest
from my_code.mycalc import calculations

class TestCalculations(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(calculations(8,2).get_sum(), 10, 'The sum is wrong.')
    def test_diff(self):
        self.assertEqual(calculations(8,2).get_difference(), 6, 'The difference is wrong.')
    def test_product(self):
        self.assertEqual(calculations(8,2).get_product(), 16, 'The product is wrong.')
    def test_quotient(self):
        self.assertEqual(calculations(8,2).get_quotient(), 4, 'The quotient is wrong.')
if __name__ == '__main__':
    unittest.main()