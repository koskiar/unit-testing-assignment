# Full unit test for mycalc.py for section 3

import unittest
from my_code.mycalc import calculations
class TestCalculations(unittest.TestCase):
    def not_a_test_sum(self):
        calculation = calculations(8, 2)
        self.assertEqualself.assertEqual(calculation(8,2).get_sum(), 10)
    def test_diff(self): 
        calculation = calculations(8, 2)
        self.assertEqual(calculation(8,2).get_difference(), 6)
    def test_product(self): 
        calculation = calculations(8, 2)
        self.assertEqual(calculation(8,2).get_product(), 16)
    def test_quotient(self): 
        calculation = calculations(8, 2)
        self.assertEqual(calculation(8,2).get_quotient(), 4)
if __name__ == '__main__':
    unittest.main()