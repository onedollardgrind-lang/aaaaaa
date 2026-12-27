"""Run the tests: python -m unittest"""

import unittest

from orders import calculate_discount, calculate_total


class OrderTests(unittest.TestCase):
    def test_small_order_has_no_discount(self):
        self.assertEqual(calculate_total({"pen": 2}), 300)

    def test_large_order_gets_discount(self):
        self.assertEqual(calculate_total({"backpack": 2}), 7020)

    def test_discount_starts_at_threshold(self):
        self.assertEqual(calculate_discount(4999), 0)
        self.assertEqual(calculate_discount(5000), 500)

    def test_unknown_product_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_total({"spaceship": 1})


if __name__ == "__main__":
    unittest.main()
