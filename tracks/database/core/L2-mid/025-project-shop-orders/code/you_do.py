"""Solutions for the exercises."""


def recent_orders(conn, customer_id, limit=5):
    """Exercise 1: newest orders of one customer with their totals."""
    return conn.execute(
        "SELECT order_id, ordered_on, total FROM order_totals "
        "WHERE customer_id = ? ORDER BY ordered_on DESC, order_id DESC LIMIT ?",
        (customer_id, limit),
    ).fetchall()


def best_sellers(conn, limit=3):
    """Exercise 2: products by quantity sold in paid orders."""
    return conn.execute(
        "SELECT products.name, SUM(order_items.quantity) AS sold "
        "FROM order_items "
        "JOIN orders ON orders.id = order_items.order_id "
        "JOIN products ON products.id = order_items.product_id "
        "WHERE orders.status = 'paid' "
        "GROUP BY products.id ORDER BY sold DESC, products.name LIMIT ?",
        (limit,),
    ).fetchall()
