import unittest
from checkout import total_cents


class CheckoutAcceptance(unittest.TestCase):
    def test_large_integer_exactness(self):
        self.assertEqual(total_cents([10**20 + 1], 50), 5 * 10**19 + 1)

    def test_round_basket_once(self):
        self.assertEqual(total_cents([1, 1], 50), 1)

    def test_zero_price(self):
        self.assertEqual(total_cents([0, 0], 37), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            total_cents([10, -1], 0)

    def test_fractional_price(self):
        with self.assertRaises(ValueError):
            total_cents([1.5], 0)

    def test_boolean_price(self):
        with self.assertRaises(ValueError):
            total_cents([True], 0)

    def test_non_list_prices(self):
        with self.assertRaises(ValueError):
            total_cents((1, 2), 0)

    def test_negative_discount(self):
        with self.assertRaises(ValueError):
            total_cents([100], -1)

    def test_overfull_discount(self):
        with self.assertRaises(ValueError):
            total_cents([100], 110)

    def test_fractional_discount(self):
        with self.assertRaises(ValueError):
            total_cents([100], 1.5)

    def test_boolean_discount(self):
        with self.assertRaises(ValueError):
            total_cents([100], True)

    def test_reject_invalid_discount_on_empty_basket(self):
        with self.assertRaises(ValueError):
            total_cents([], 101)
