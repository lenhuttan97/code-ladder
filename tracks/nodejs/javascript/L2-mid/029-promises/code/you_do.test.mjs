import assert from 'node:assert/strict';
import { test } from 'node:test';
import { delay, promisify, withTimeout } from './you_do.mjs';

test('delay resolves with the value', async () => {
  assert.equal(await delay(1, 'x'), 'x');
});

test('withTimeout', async () => {
  assert.equal(await withTimeout(delay(1, 'ok'), 50), 'ok');
  await assert.rejects(withTimeout(delay(50), 1), /timed out after 1 ms/);
  await assert.rejects(withTimeout(Promise.reject(new Error('down')), 50), /down/);
});

test('promisify', async () => {
  const half = promisify((n, callback) => (n % 2 ? callback(new Error('odd')) : callback(null, n / 2)));
  assert.equal(await half(10), 5);
  await assert.rejects(half(3), /odd/);
});
