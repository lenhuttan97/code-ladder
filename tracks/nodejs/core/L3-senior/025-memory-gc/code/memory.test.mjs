import assert from 'node:assert/strict';
import { test } from 'node:test';

import { Session } from './samples/objects.mjs';
import { countObjects, growth } from './snapshot.mjs';
import { TtlCache } from './youDo.mjs';

test('growth finds the class that grew', () => {
  const before = new Map([['A', { count: 5 }], ['B', { count: 1 }]]);
  const after = new Map([['A', { count: 6 }], ['B', { count: 9 }], ['C', { count: 3 }]]);
  assert.deepEqual(growth(before, after, 2), [{ name: 'B', grew: 8 }, { name: 'C', grew: 3 }]);
});

test('TtlCache forgets old entries and stays small', () => {
  let now = 0;
  const cache = new TtlCache({ ttlMs: 100, max: 2, clock: () => now });
  cache.set('a', 1);
  assert.equal(cache.get('a'), 1);
  now = 100;
  assert.equal(cache.get('a'), undefined);
  for (const key of ['b', 'c', 'd']) cache.set(key, key);
  assert.equal(cache.size, 2);
  assert.equal(cache.get('b'), undefined);
});

test('the cache releases what it dropped', async () => {
  const cache = new TtlCache({ ttlMs: 1000, max: 10 });
  for (let i = 0; i < 500; i++) cache.set(i, new Session(i));
  assert.equal((await countObjects()).get('Session').count, 10);
  assert.equal(cache.size, 10);
});
