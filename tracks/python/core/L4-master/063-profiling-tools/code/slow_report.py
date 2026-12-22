# module: a report that is slow for one clear reason.
def load_orders(count=3000):
    return [{"id": n, "customer": n % 700, "total": n % 90} for n in range(count)]


def customer_ids(orders):
    found = []
    for order in orders:
        if order["customer"] not in found:
            found.append(order["customer"])
    return found


def total_for(orders, customer):
    return sum(order["total"] for order in orders if order["customer"] == customer)


def build_report(orders):
    return {customer: total_for(orders, customer) for customer in customer_ids(orders)}
