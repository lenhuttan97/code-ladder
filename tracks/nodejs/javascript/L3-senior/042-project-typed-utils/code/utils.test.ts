import assert from 'node:assert/strict';
import { test } from 'node:test';

import { chunk, firstOr, pick, sortBy } from './utils.ts';
import { omit, uniqueBy } from './you_do.ts';

test('chunk keeps every item once', () => {
  assert.deepEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]);
  assert.deepEqual(chunk([], 2), []);
});

test('chunk refuses a size that would loop forever', () => {
  for (const size of [0, -1, 1.5, NaN]) assert.throws(() => chunk([1], size), RangeError);
});

test('sortBy does not change its input', () => {
  const input = [{ n: 10 }, { n: 9 }];
  assert.deepEqual(sortBy(input, (item) => item.n), [{ n: 9 }, { n: 10 }]);
  assert.deepEqual(input, [{ n: 10 }, { n: 9 }]);
});

test('firstOr accepts falsy values', () => {
  assert.equal(firstOr([0], 5), 0);
  assert.equal(firstOr<string>([], 'none'), 'none');
});

test('pick and omit split an object', () => {
  const user = { id: 1, name: 'Lan', password: 'x' };
  assert.deepEqual(pick(user, ['id']), { id: 1 });
  assert.deepEqual(omit(user, ['password']), { id: 1, name: 'Lan' });
  assert.equal(user.password, 'x');
});

test('uniqueBy keeps the first of each key', () => {
  const items = [{ id: 1, v: 'a' }, { id: 2, v: 'b' }, { id: 1, v: 'c' }];
  assert.deepEqual(uniqueBy(items, (item) => item.id), items.slice(0, 2));
});
