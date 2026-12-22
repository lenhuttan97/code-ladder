import assert from 'node:assert/strict';
import { test } from 'node:test';
import { RecentCache, firstRepeated, groupBy, unique } from './you_do.mjs';

test('unique keeps the first position', () => {
  assert.deepEqual(unique([3, 1, 3, 2, 1]), [3, 1, 2]);
});

test('firstRepeated', () => {
  assert.equal(firstRepeated(['a', 'b', 'c', 'b', 'a']), 'b');
  assert.equal(firstRepeated([1, '1']), undefined);
});

test('groupBy', () => {
  const groups = groupBy([1, 2, 3, 4], (n) => (n % 2 ? 'odd' : 'even'));
  assert.deepEqual([...groups], [['odd', [1, 3]], ['even', [2, 4]]]);
});

test('RecentCache drops the least recently used key', () => {
  const cache = new RecentCache(2);
  cache.set('a', 1);
  cache.set('b', undefined);
  cache.get('a');
  cache.set('c', 3);
  assert.deepEqual([cache.get('a'), cache.get('b'), cache.get('c')], [1, undefined, 3]);
});
