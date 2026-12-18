"""Item prices and customer discounts."""

from shop.money import round_money

TIER_DISCOUNTS = {"gold": 0.10, "silver": 0.05}


def discount_rate(tier):
    """Return the discount for a customer tier, such as "gold"."""
    return TIER_DISCOUNTS.get(tier, 0.0)


def order_total(items, tier):
    """Total of (unit_price, quantity) pairs after the tier discount."""
    subtotal = sum(price * quantity for price, quantity in items)
    return round_money(subtotal * (1 - discount_rate(tier)))
