from shop import open_shop, place_order

conn = open_shop()
conn.execute("INSERT INTO customers VALUES (1, 'Lan')")
conn.execute("INSERT INTO products VALUES (1, 'Vở', 10000, 20), (2, 'Bút bi', 5000, 10)")
place_order(conn, 1, "2026-01-10", {1: 1, 2: 1})

print("order total:", conn.execute("SELECT SUM(total) FROM order_totals").fetchone()[0])
print("joined total:", conn.execute("""
    SELECT SUM(order_totals.total)
    FROM order_totals
    JOIN order_items ON order_items.order_id = order_totals.order_id
""").fetchone()[0])
conn.close()
