import assert from 'node:assert/strict';
import { test } from 'node:test';

import { createStore, deepEqual, deepFreeze } from './youDo.mjs';

test('deepEqual', () => {
  assert.ok(deepEqual({ a: [1, { b: NaN }] }, { a: [1, { b: NaN }] }));
  for (const [a, b] of [[{ a: 1 }, { a: 2 }], [{ a: undefined }, { b: 1 }], [[], {}], [null, {}], [[1], [1, 2]]]) {
    assert.ok(!deepEqual(a, b));
  }
});

test('deepFreeze handles cycles', () => {
  const value = { inner: { n: 1 } };
  value.self = value;
  deepFreeze(value);
  assert.throws(() => { value.inner.n = 2; }, TypeError);
});

test('unsubscribe releases the listener', () => {
  const store = createStore();
  const stop = store.subscribe(() => {});
  assert.equal(store.listenerCount, 1);
  stop();
  assert.equal(store.listenerCount, 0);
});
