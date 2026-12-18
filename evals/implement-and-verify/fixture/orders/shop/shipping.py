"""Shipping fees for an order."""

STANDARD_FEE = 4.90
EXPRESS_FEE = 9.90


def shipping_fee(subtotal, member, international, express):
    """Fee for an order: free standard shipping over 50, express costs 9.90."""
    if express:
        return EXPRESS_FEE
    if subtotal > 50:
        return 0.0
    return STANDARD_FEE
