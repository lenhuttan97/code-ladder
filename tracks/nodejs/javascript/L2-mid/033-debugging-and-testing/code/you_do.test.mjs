import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import { isExpired, parsePrice } from './you_do.mjs';

describe('parsePrice', () => {
  test('reads Vietnamese prices', () => {
    assert.equal(parsePrice('30.000₫'), 30000);
    assert.equal(parsePrice(' 1.250.000 đ '), 1250000);
  });

  test('rejects anything else', () => {
    for (const text of ['', 'abc', '-5', '30k']) {
      assert.throws(() => parsePrice(text), TypeError, text);
    }
  });
});

test('isExpired takes the clock as a parameter', () => {
  const coupon = { expiresAt: new Date('2026-06-01T00:00:00Z') };
  assert.equal(isExpired(coupon, new Date('2026-05-31T23:59:59Z')), false);
  assert.equal(isExpired(coupon, new Date('2026-06-01T00:00:00Z')), true);
});
