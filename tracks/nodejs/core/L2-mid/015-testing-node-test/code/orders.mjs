// module: code under test
export class OutOfStockError extends Error {
  name = 'OutOfStockError';
}

/** store: { getStock(id), saveOrder(order) }, mailer: { send(to, text) } */
export function createOrderService({ store, mailer, now = () => new Date() }) {
  return {
    async place({ productId, quantity, email }) {
      if (!Number.isInteger(quantity) || quantity < 1) {
        throw new RangeError('quantity must be a positive whole number');
      }
      const stock = await store.getStock(productId);
      if (stock < quantity) {
        throw new OutOfStockError(`${productId}: ${stock} left`);
      }
      const order = { productId, quantity, createdAt: now().toISOString() };
      await store.saveOrder(order);
      await mailer.send(email, `Đã nhận đơn ${productId} x${quantity}`).catch(() => {});
      return order;
    },
  };
}
