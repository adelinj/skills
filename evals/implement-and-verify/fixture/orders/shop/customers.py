"""Customer records as the account service sends them."""


def load_customer(record):
    """Read a customer record; the account service writes tiers in capitals."""
    return {"id": record["id"], "tier": record["tier"]}
