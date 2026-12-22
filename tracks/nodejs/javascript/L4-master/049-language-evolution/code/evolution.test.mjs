import assert from 'node:assert/strict';
import test from 'node:test';
import { escapeRegExp } from './escape.mjs';
import { checks, report } from './support.mjs';
import { getOrInsert } from './you_do.mjs';

test('an escaped text always matches itself', () => {
  for (const text of ['a.b', '1+1=2', '(x)[y]{z}', 'c:\\temp', '^$|*?', 'x-y/z']) {
    assert.match(text, new RegExp(`^${escapeRegExp(text)}$`));
  }
});

test('the report has one line per check', () => {
  assert.equal(report().length, Object.keys(checks).length);
});

test('getOrInsert keeps the first value, even undefined', () => {
  const map = new Map([['a', undefined]]);
  assert.equal(getOrInsert(map, 'a', 1), undefined);
  assert.equal(getOrInsert(map, 'b', 2), 2);
});
