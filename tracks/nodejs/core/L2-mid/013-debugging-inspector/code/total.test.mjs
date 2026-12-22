import assert from 'node:assert/strict';
import { test } from 'node:test';

export function total(items, shipping) {
  const fee = Number(shipping);
  if (!Number.isFinite(fee) || fee < 0) {
    throw new RangeError(`bad shipping fee: ${shipping}`);
  }
  return items.reduce((sum, item) => sum + item.price * Number(item.quantity), fee);
}

const cart = [{ price: 30000, quantity: 2 }, { price: 45000, quantity: '1' }];

test('shipping from the query string is a number', () => {
  assert.equal(total(cart, '15000'), 120000);
  assert.equal(total(cart, 0), 105000);
});

test('rejects a fee that is not a number', () => {
  assert.throws(() => total(cart, 'abc'), RangeError);
});
