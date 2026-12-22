import assert from 'node:assert/strict';
import test from 'node:test';
import { countWords } from './you_do.mjs';

test('counts words, even names that every object already has', () => {
  assert.deepEqual([...countWords(['a', 'constructor', 'a'])], [['a', 2], ['constructor', 1]]);
});
