import assert from 'node:assert/strict';
import { test } from 'node:test';
import { parseAge, tryAll, withResource } from './you_do.mjs';

const fail = (message) => () => {
  throw new Error(message);
};

test('parseAge accepts whole numbers only', () => {
  assert.equal(parseAge(' 20 '), 20);
  for (const text of ['', '  ', 'abc', '1.5', '-1']) {
    assert.throws(() => parseAge(text), RangeError);
  }
});

test('tryAll returns the first success or every error', () => {
  assert.equal(tryAll([fail('a'), () => 'ok', fail('never runs')]), 'ok');
  assert.throws(() => tryAll([fail('a'), fail('b')]), (error) => {
    assert.deepEqual(error.errors.map((item) => item.message), ['a', 'b']);
    return true;
  });
});

test('withResource always closes', () => {
  let closed = 0;
  const open = () => ({ value: 5, close: () => (closed += 1) });
  assert.equal(withResource(open, (resource) => resource.value), 5);
  assert.throws(() => withResource(open, fail('boom')), /boom/);
  assert.equal(closed, 2);
});
