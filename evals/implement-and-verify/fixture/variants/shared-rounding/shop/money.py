"""Money helpers shared by order totals, invoices and refunds."""


def round_money(amount):
    """Round an amount to cents."""
    return round(amount, 2)
