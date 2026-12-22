from shop_db import open_db, record_queries


def customers_with_orders(conn):
    result = {}
    rows = conn.execute("""
        SELECT c.name, o.total
        FROM customers AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        ORDER BY c.id, o.id
    """)
    for name, total in rows:
        totals = result.setdefault(name, [])
        if total is not None:
            totals.append(total)
    return result


if __name__ == "__main__":
    conn = open_db()
    log = record_queries(conn)
    print(customers_with_orders(conn))
    print("queries:", len(log))
