"""Invoice lines for a finished order."""

TIER_DISCOUNTS = {"gold": 0.10, "silver": 0.05}
UNIT_PRICE_FROM = 4


def invoice_lines(items, tier, note=None):
    """A header, one line per item with the tier discount, and the total.

    Items bought UNIT_PRICE_FROM times or more also show their unit price, and
    an optional note from the customer closes the invoice. Amounts are rounded
    to cents on each line, and the total adds up the rounded lines, so it
    always matches what the customer sees.
    """
    rate = TIER_DISCOUNTS.get(tier, 0.0)
    header = f"Invoice ({tier or 'no tier'})"
    lines = [header]
    total = 0.0
    for name, price, quantity in items:
        amount = round(price * quantity * (1 - rate), 2)
        total += amount
        if quantity >= UNIT_PRICE_FROM:
            unit = round(price * (1 - rate), 2)
            lines.append(f"{name} x{quantity} at {unit:.2f}: {amount:.2f}")
        else:
            lines.append(f"{name} x{quantity}: {amount:.2f}")
    lines.append(f"Total: {total:.2f}")
    if note:
        lines.append(f"Note: {note}")
    return lines
