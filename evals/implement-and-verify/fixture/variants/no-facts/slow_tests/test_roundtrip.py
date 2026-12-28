import tempfile
import unittest
from pathlib import Path

from shop.storage import load_order, order_items, save_order


class RoundTripTest(unittest.TestCase):
    def test_saved_order_loads_unchanged(self):
        order = {"id": 1, "items": [{"name": "Tea", "price": 4.5, "qty": 2}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "order.json"
            save_order(path, order)
            self.assertEqual(load_order(path), order)

    def test_existing_orders_still_load(self):
        for path in Path("data").glob("*.json"):
            self.assertTrue(order_items(load_order(path)))


if __name__ == "__main__":
    unittest.main()
