"""Invoice lines for a finished order."""

TIER_DISCOUNTS = {"gold": 0.10, "silver": 0.05}


def invoice_lines(items, tier):
    """One line per item, with the tier discount applied to each line.

    tier is the customer's tier as the account service sends it, in capitals,
    such as "GOLD".
    """
    rate = TIER_DISCOUNTS.get(tier, 0.0)
    lines = []
    for name, price, quantity in items:
        amount = round(price * quantity * (1 - rate), 2)
        lines.append(f"{name} x{quantity}: {amount:.2f}")
    return lines
