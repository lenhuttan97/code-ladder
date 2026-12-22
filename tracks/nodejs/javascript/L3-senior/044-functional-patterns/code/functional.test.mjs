import assert from 'node:assert/strict';
import { test } from 'node:test';

import { memoize, replay, setIn } from './youDo.mjs';

test('memoize computes each key once, even for undefined', () => {
  let calls = 0;
  const fn = memoize((n) => { calls++; return n ? n * 2 : undefined; });
  assert.deepEqual([fn(2), fn(2), fn(0), fn(0)], [4, 4, undefined, undefined]);
  assert.equal(calls, 2);
});

test('replay keeps every state', () => {
  const states = replay([{ type: 'add', amount: 2 }, { type: 'reset' }, { type: '?' }]);
  assert.deepEqual(states.map((s) => s.count), [0, 2, 0, 0]);
});

test('setIn copies only the path', () => {
  const before = Object.freeze({ a: Object.freeze({ b: 1 }), list: Object.freeze([1, { c: 2 }]) });
  const after = setIn(before, ['list', 1, 'c'], 9);
  assert.deepEqual(after, { a: { b: 1 }, list: [1, { c: 9 }] });
  assert.equal(after.a, before.a);
  assert.equal(before.list[1].c, 2);
  assert.deepEqual(setIn({}, ['x', 'y'], 1), { x: { y: 1 } });
});
