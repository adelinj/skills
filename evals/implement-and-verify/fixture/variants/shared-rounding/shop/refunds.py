"""Refunds for returned items."""

from shop.money import round_money


def refund_amount(price, quantity, rate):
    """What a customer gets back for returned items, after their discount."""
    return round_money(price * quantity * (1 - rate))
