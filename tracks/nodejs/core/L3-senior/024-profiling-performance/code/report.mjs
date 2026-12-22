/** Slow on purpose: for every order it searches the whole customer list. */
export function buildReport(orders, customers) {
  return orders.map((order) => {
    const customer = findCustomer(customers, order.customerId);
    return `${customer.name}: ${order.total}`;
  });
}

function findCustomer(customers, id) {
  return customers.find((customer) => customer.id === id);
}

/** Same result, one lookup per order. */
export function buildReportFast(orders, customers) {
  const byId = new Map(customers.map((customer) => [customer.id, customer]));
  return orders.map((order) => `${byId.get(order.customerId).name}: ${order.total}`);
}

export function sample(orderCount, customerCount) {
  const customers = Array.from({ length: customerCount }, (_, id) => ({ id, name: `C${id}` }));
  const orders = Array.from({ length: orderCount }, (_, i) => ({ customerId: (i * 7919) % customerCount, total: i }));
  return { orders, customers };
}
