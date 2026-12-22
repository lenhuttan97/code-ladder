import assert from 'node:assert/strict';
import { test } from 'node:test';
import { pages, walk, zip } from './you_do.mjs';

test('zip stops at the shorter input', () => {
  assert.deepEqual([...zip([1, 2, 3], 'ab')], [[1, 'a'], [2, 'b']]);
  assert.deepEqual([...zip([], [1])], []);
});

test('walk goes depth first', () => {
  const tree = { name: 'src', children: [{ name: 'lib', children: [{ name: 'a.js' }] }, { name: 'b.js' }] };
  assert.deepEqual([...walk(tree)], ['src', 'lib', 'a.js', 'b.js']);
});

test('pages loads a page only when needed', async () => {
  const loaded = [];
  const loadPage = async (page) => {
    loaded.push(page);
    return { items: [`${page}a`, `${page}b`], next: page < 3 ? page + 1 : null };
  };
  const seen = [];
  for await (const item of pages(loadPage)) {
    seen.push(item);
    if (seen.length === 3) break;
  }
  assert.deepEqual(seen, ['1a', '1b', '2a']);
  assert.deepEqual(loaded, [1, 2]);
});
