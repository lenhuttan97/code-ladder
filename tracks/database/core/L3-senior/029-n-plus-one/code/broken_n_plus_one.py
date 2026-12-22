from shop_db import open_db, record_queries


def customers_with_orders(conn):
    result = {}
    for customer_id, name in conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall():
        rows = conn.execute("SELECT total FROM orders WHERE customer_id = ? ORDER BY id", (customer_id,))
        result[name] = [total for (total,) in rows]
    return result


if __name__ == "__main__":
    conn = open_db()
    log = record_queries(conn)
    print(customers_with_orders(conn))
    print("\n".join(log))
    print("queries:", len(log))
