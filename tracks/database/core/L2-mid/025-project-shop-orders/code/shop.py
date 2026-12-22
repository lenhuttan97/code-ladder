"""Orders for a small shop: place, cancel, and report."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path


class OrderError(Exception):
    """The order cannot be accepted; nothing was saved."""


def open_shop(path=":memory:"):
    conn = sqlite3.connect(path, isolation_level=None)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript((Path(__file__).parent / "schema.sql").read_text(encoding="utf-8"))
    return conn


@contextmanager
def transaction(conn):
    conn.execute("BEGIN IMMEDIATE")
    try:
        yield
        conn.execute("COMMIT")
    except BaseException:
        conn.execute("ROLLBACK")
        raise


def place_order(conn, customer_id, ordered_on, items):
    """items maps product_id to quantity. Return the new order id."""
    if not items:
        raise OrderError("order has no items")
    with transaction(conn):
        if conn.execute("SELECT 1 FROM customers WHERE id = ?", (customer_id,)).fetchone() is None:
            raise OrderError(f"customer {customer_id} not found")
        order_id = conn.execute(
            "INSERT INTO orders (customer_id, ordered_on) VALUES (?, ?)", (customer_id, ordered_on)
        ).lastrowid
        for product_id, quantity in items.items():
            if quantity <= 0:
                raise OrderError("quantity must be positive")
            taken = conn.execute(
                "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
                (quantity, product_id, quantity),
            )
            if taken.rowcount != 1:
                raise OrderError(f"product {product_id}: not found or not enough stock")
            conn.execute(
                "INSERT INTO order_items (order_id, product_id, quantity, unit_price) "
                "SELECT ?, id, ?, price FROM products WHERE id = ?",
                (order_id, quantity, product_id),
            )
    return order_id


def cancel_order(conn, order_id):
    with transaction(conn):
        changed = conn.execute(
            "UPDATE orders SET status = 'cancelled' WHERE id = ? AND status = 'paid'", (order_id,)
        )
        if changed.rowcount != 1:
            raise OrderError(f"order {order_id} is not a paid order")
        conn.execute(
            "UPDATE products SET stock = stock + order_items.quantity FROM order_items "
            "WHERE order_items.product_id = products.id AND order_items.order_id = ?",
            (order_id,),
        )


def monthly_revenue(conn):
    """Rows of (month, revenue, running_total), cancelled orders excluded."""
    return conn.execute("""
        WITH months AS (
            SELECT substr(ordered_on, 1, 7) AS month, SUM(total) AS revenue
            FROM order_totals
            WHERE status = 'paid'
            GROUP BY month
        )
        SELECT month, revenue, SUM(revenue) OVER (ORDER BY month) AS running_total
        FROM months
        ORDER BY month
    """).fetchall()


def best_customer_per_month(conn):
    """Rows of (month, name, spent); customers tied for first all appear."""
    return conn.execute("""
        WITH spending AS (
            SELECT substr(ordered_on, 1, 7) AS month, customer_id, SUM(total) AS spent
            FROM order_totals
            WHERE status = 'paid'
            GROUP BY month, customer_id
        ),
        ranked AS (
            SELECT month, customer_id, spent,
                   RANK() OVER (PARTITION BY month ORDER BY spent DESC) AS position
            FROM spending
        )
        SELECT ranked.month, customers.name, ranked.spent
        FROM ranked
        JOIN customers ON customers.id = ranked.customer_id
        WHERE ranked.position = 1
        ORDER BY ranked.month, customers.name
    """).fetchall()
