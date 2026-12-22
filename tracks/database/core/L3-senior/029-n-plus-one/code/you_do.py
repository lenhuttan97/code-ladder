"""Solutions for the exercises."""
import contextlib

from shop_db import record_queries


def spending(conn):
    """Exercise 1: when only a total is needed, let the database add it up."""
    return dict(conn.execute("""
        SELECT c.name, COALESCE(SUM(o.total), 0)
        FROM customers AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        GROUP BY c.id
        ORDER BY c.id
    """))


@contextlib.contextmanager
def max_queries(conn, limit):
    """Exercise 2: fail when a block runs more than `limit` statements."""
    log = record_queries(conn)
    try:
        yield log
    finally:
        conn.set_trace_callback(None)
    if len(log) > limit:
        raise AssertionError(f"{len(log)} queries, limit is {limit}. First: {log[0]}")


def latest_order(conn, page_size):
    """Exercise 3: the latest order of each customer on one page, in one query."""
    return conn.execute("""
        SELECT c.name, MAX(o.id)
        FROM (SELECT id, name FROM customers ORDER BY id LIMIT ?) AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        GROUP BY c.id
        ORDER BY c.id
    """, (page_size,)).fetchall()
