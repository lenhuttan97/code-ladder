from shop_db import open_db, record_queries


def customers_with_orders(conn):
    customers = conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall()
    if not customers:
        return {}
    totals = {customer_id: [] for customer_id, _ in customers}
    marks = ", ".join("?" for _ in totals)
    rows = conn.execute(
        f"SELECT customer_id, total FROM orders WHERE customer_id IN ({marks}) ORDER BY id",
        list(totals),
    )
    for customer_id, total in rows:
        totals[customer_id].append(total)
    return {name: totals[customer_id] for customer_id, name in customers}


if __name__ == "__main__":
    conn = open_db()
    log = record_queries(conn)
    print(customers_with_orders(conn))
    print("queries:", len(log))
