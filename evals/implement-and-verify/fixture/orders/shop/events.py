"""Builds the order_placed event that the payments team consumes."""


def order_placed(order_id, total):
    return {"order_id": order_id, "total": total}
