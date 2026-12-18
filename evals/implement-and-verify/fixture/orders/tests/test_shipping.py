import unittest

from shop.shipping import shipping_fee


class ShippingFeeTest(unittest.TestCase):
    def test_small_order_pays_standard(self):
        self.assertEqual(shipping_fee(20.0, False, False, False), 4.90)


if __name__ == "__main__":
    unittest.main()
