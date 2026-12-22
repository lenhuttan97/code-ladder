from shop import (
    OrderError, best_customer_per_month, cancel_order, monthly_revenue, open_shop, place_order,
)

conn = open_shop()
conn.execute("INSERT INTO customers VALUES (1, 'Lan'), (2, 'Minh')")
conn.execute("INSERT INTO products VALUES (1, 'Vở', 10000, 20), (2, 'Bút bi', 5000, 10)")

place_order(conn, 1, "2026-01-10", {1: 5, 2: 2})
place_order(conn, 2, "2026-01-15", {1: 3})
place_order(conn, 2, "2026-02-01", {2: 4})
mistake = place_order(conn, 1, "2026-02-03", {1: 10})
cancel_order(conn, mistake)

try:
    place_order(conn, 1, "2026-02-05", {1: 1, 2: 99})
except OrderError as error:
    print("rejected:", error)

print("stock:", conn.execute("SELECT name, stock FROM products").fetchall())
print("orders:", conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
for row in monthly_revenue(conn):
    print("revenue:", row)
for row in best_customer_per_month(conn):
    print("best:", row)
conn.close()
