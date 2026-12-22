import assert from 'node:assert/strict';
import { beforeEach, describe, it, mock } from 'node:test';
import { OutOfStockError, createOrderService } from './orders.mjs';

describe('place order', () => {
  let store;
  let mailer;
  let service;
  const request = { productId: 'tea', quantity: 2, email: 'lan@example.com' };

  beforeEach(() => {
    store = { getStock: mock.fn(async () => 5), saveOrder: mock.fn(async () => {}) };
    mailer = { send: mock.fn(async () => {}) };
    service = createOrderService({ store, mailer, now: () => new Date('2026-03-01T00:00:00Z') });
  });

  it('saves the order with its time', async () => {
    const order = await service.place(request);
    assert.deepEqual(order, { productId: 'tea', quantity: 2, createdAt: '2026-03-01T00:00:00.000Z' });
    assert.deepEqual(store.saveOrder.mock.calls[0].arguments, [order]);
  });

  it('confirms by email once', async () => {
    await service.place(request);
    assert.equal(mailer.send.mock.callCount(), 1);
    assert.equal(mailer.send.mock.calls[0].arguments[0], 'lan@example.com');
  });

  it('refuses when stock is too low, and saves nothing', async () => {
    store.getStock.mock.mockImplementation(async () => 1);
    await assert.rejects(service.place(request), OutOfStockError);
    assert.equal(store.saveOrder.mock.callCount(), 0);
    assert.equal(mailer.send.mock.callCount(), 0);
  });

  it('keeps the order when the email fails', async () => {
    mailer.send.mock.mockImplementation(async () => {
      throw new Error('smtp down');
    });
    await service.place(request);
    assert.equal(store.saveOrder.mock.callCount(), 1);
  });

  for (const quantity of [0, -1, 1.5, '2', undefined]) {
    it(`refuses quantity ${JSON.stringify(quantity)}`, async () => {
      await assert.rejects(service.place({ ...request, quantity }), RangeError);
      assert.equal(store.getStock.mock.callCount(), 0);
    });
  }
});
