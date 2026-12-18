import unittest

from shop.invoice import invoice_lines


class InvoiceLinesTest(unittest.TestCase):
    def test_line_without_discount(self):
        self.assertEqual(
            invoice_lines([("Tea", 4.5, 2)], None),
            ["Invoice (no tier)", "Tea x2: 9.00", "Total: 9.00"],
        )

    def test_unit_price_from_four_items(self):
        self.assertEqual(
            invoice_lines([("Cup", 2.0, 4)], "gold", note="Thanks"),
            ["Invoice (gold)", "Cup x4 at 1.80: 7.20", "Total: 7.20", "Note: Thanks"],
        )


if __name__ == "__main__":
    unittest.main()
