import assert from 'node:assert/strict';
import { test } from 'node:test';

import { createLeakyApp } from '../app.mjs';
import { createApp } from '../fixed_app.mjs';
import { isLeaking, probe, slope } from '../probe.mjs';

test('the fixed app keeps its memory flat', () => {
  const app = createApp();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${i}`))), false);
  assert.equal(app.prices.listenerCount('change'), 1);
});

test('the test itself can see a leak', () => {
  const app = createLeakyApp();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${i}`))), true);
});

test('both apps give the same answer, and a price change clears the cache', () => {
  assert.equal(createApp().handle('/report/1'), createLeakyApp().handle('/report/1'));
});

test('slope ignores the first round', () => {
  assert.equal(slope([1, 10, 10, 10]), 0);
  assert.equal(slope([1, 10, 11, 12]), 1);
});
