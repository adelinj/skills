import tempfile
import unittest
from pathlib import Path

from shop.storage import load_order, order_items, save_order

DATA = Path(__file__).resolve().parent.parent / "data"


class RoundTripTest(unittest.TestCase):
    def test_saved_order_loads_unchanged(self):
        order = {"id": 1, "items": [{"name": "Tea", "price": 4.5, "qty": 2}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "order.json"
            save_order(path, order)
            self.assertEqual(load_order(path), order)

    def test_an_order_saved_earlier_still_loads(self):
        order = load_order(DATA / "order-1001.json")
        self.assertEqual(order_items(order), [("Tea", 4.5, 2)])


if __name__ == "__main__":
    unittest.main()
