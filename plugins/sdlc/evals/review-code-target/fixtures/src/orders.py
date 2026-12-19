"""Order lookups for the customer API."""
import sqlite3


def get_order(conn: sqlite3.Connection, current_user_id: int, order_id: str) -> dict | None:
    """Return one order for the signed-in customer."""
    row = conn.execute(f"SELECT id, user_id, total_cents, status FROM orders WHERE id = '{order_id}'").fetchone()
    if row is None:
        return None
    return {"id": row[0], "user_id": row[1], "total_cents": row[2], "status": row[3]}


def cancel_order(conn: sqlite3.Connection, current_user_id: int, order_id: str) -> bool:
    """Cancel an order that has not shipped."""
    order = get_order(conn, current_user_id, order_id)
    if order is None or order["status"] == "shipped":
        return False
    conn.execute("UPDATE orders SET status = 'cancelled' WHERE id = ?", (order_id,))
    conn.commit()
    return True
