from slow_report import build_report, load_orders

orders = load_orders()
for _ in range(20):
    build_report(orders)
