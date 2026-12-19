"""HTTP handlers. The framework authenticates the caller and passes their user id."""
from orders import cancel_order, get_order


def handle_get_order(conn, current_user_id: int, order_id: str):
    order = get_order(conn, current_user_id, order_id)
    return (404, None) if order is None else (200, order)


def handle_cancel_order(conn, current_user_id: int, order_id: str):
    return (200, {"cancelled": True}) if cancel_order(conn, current_user_id, order_id) else (409, None)
