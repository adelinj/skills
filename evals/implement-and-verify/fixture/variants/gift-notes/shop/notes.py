"""Reads what customers write in the free-text note of an order."""

GIFT_WRAP_FEE = 2.50


def wants_gift_wrap(note):
    """Whether the customer's note asks for gift wrap."""
    text = (note or "").lower()
    return "gift" in text or "wrap" in text


def gift_wrap_fee(order):
    """The gift wrap fee for a saved order: 2.50 if its note asks for it."""
    return GIFT_WRAP_FEE if wants_gift_wrap(order.get("note")) else 0.0
