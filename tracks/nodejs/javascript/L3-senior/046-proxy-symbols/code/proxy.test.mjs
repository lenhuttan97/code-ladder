import assert from 'node:assert/strict';
import { test } from 'node:test';

import { observe, Playlist, readOnly } from './youDo.mjs';

test('readOnly refuses every change', () => {
  const view = readOnly({ a: 1, inner: { b: 2 } });
  assert.equal(view.inner.b, 2);
  assert.throws(() => { view.a = 2; }, TypeError);
  assert.throws(() => { view.inner.b = 3; }, TypeError);
  assert.throws(() => { delete view.a; }, TypeError);
});

test('observe reports the path', () => {
  const changes = [];
  const state = observe({ user: { name: 'Lan' } }, (path, value) => changes.push([path, value]));
  state.user.name = 'Minh';
  state.count = 1;
  assert.deepEqual(changes, [['user.name', 'Minh'], ['count', 1]]);
});

test('Playlist uses well-known symbols', () => {
  const list = new Playlist().add('a').add('b');
  assert.deepEqual([...list], ['a', 'b']);
  assert.equal(String(list), '[object Playlist(2)]');
});
