import unittest

from shop.invoice import invoice_lines


class InvoiceLinesTest(unittest.TestCase):
    def test_line_without_discount(self):
        self.assertEqual(invoice_lines([("Tea", 4.5, 2)], None), ["Tea x2: 9.00"])


if __name__ == "__main__":
    unittest.main()
