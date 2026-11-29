import unittest
from checkout import total_cents


class CheckoutContract(unittest.TestCase):
    def test_ten_percent_discount(self):
        self.assertEqual(total_cents([10_000, 10_000], 10), 18_000)

    def test_no_discount(self):
        self.assertEqual(total_cents([5_000], 0), 5_000)

    def test_full_discount(self):
        self.assertEqual(total_cents([10_000], 100), 0)

    def test_empty_basket(self):
        self.assertEqual(total_cents([], 25), 0)

    def test_half_cent_rounds_up(self):
        self.assertEqual(total_cents([101], 50), 51)

    def test_fractional_cent_rounds_to_nearest(self):
        self.assertEqual(total_cents([103], 10), 93)

    def test_discount_applies_after_summing(self):
        self.assertEqual(total_cents([999, 2501], 20), 2800)


if __name__ == "__main__":
    unittest.main()
