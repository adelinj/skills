"""Invoice lines for a finished order."""

from shop.money import round_money
from shop.pricing import discount_rate


def invoice_lines(items, tier):
    """One line per item, with the tier discount applied to each line."""
    rate = discount_rate(tier)
    lines = []
    for name, price, quantity in items:
        amount = round_money(price * quantity * (1 - rate))
        lines.append(f"{name} x{quantity}: {amount:.2f}")
    return lines
