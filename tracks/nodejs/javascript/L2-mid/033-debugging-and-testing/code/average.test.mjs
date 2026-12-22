import assert from 'node:assert/strict';
import { test } from 'node:test';
import { average } from './average.mjs';

test('average includes the first score', () => {
  assert.equal(average([10, 8, 6]), 8);
});

test('average of one score is that score', () => {
  assert.equal(average([7]), 7);
});

test('average rejects an empty list', () => {
  assert.throws(() => average([]), RangeError);
});
