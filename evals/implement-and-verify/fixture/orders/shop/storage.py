"""Saves and loads orders as JSON files in data/."""

import json
from pathlib import Path


def save_order(path, order):
    Path(path).write_text(json.dumps(order, indent=2, sort_keys=True))


def load_order(path):
    return json.loads(Path(path).read_text())


def order_items(order):
    """(name, price, quantity) for each item of a saved order."""
    return [(item["name"], item["price"], item["qty"]) for item in order["items"]]
