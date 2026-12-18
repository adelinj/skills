import unittest

from shop.pricing import order_total


class OrderTotalTest(unittest.TestCase):
    def test_no_tier_pays_full_price(self):
        self.assertEqual(order_total([(19.99, 3)], None), 59.97)

    def test_silver_gets_five_percent(self):
        self.assertEqual(order_total([(10.0, 2)], "silver"), 19.0)


if __name__ == "__main__":
    unittest.main()
