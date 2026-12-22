import assert from 'node:assert/strict';
import { test } from 'node:test';

import { work } from './fake.mjs';
import { allOrCancel, mapLimit } from './youDo.mjs';

test('allOrCancel returns every value', async () => {
  assert.deepEqual(await allOrCancel([() => work('a', 10), () => work('b', 1)]), ['a', 'b']);
});

test('allOrCancel stops the others', async () => {
  let cancelled = false;
  const slow = (signal) => work('slow', 5000, { signal }).catch((error) => { cancelled = true; throw error; });
  await assert.rejects(allOrCancel([slow, () => work('bad', 5, { fail: true })]), /bad failed/);
  await new Promise(setImmediate);
  assert.equal(cancelled, true);
});

test('mapLimit keeps order and respects the limit', async () => {
  let running = 0;
  let most = 0;
  const result = await mapLimit([30, 5, 20, 1, 10], 2, async (ms) => {
    most = Math.max(most, ++running);
    await work('x', ms);
    running--;
    return ms * 2;
  });
  assert.deepEqual(result, [60, 10, 40, 2, 20]);
  assert.equal(most, 2);
  assert.deepEqual(await mapLimit([], 3, assert.fail), []);
});

test('an aborted signal stops work at once', async () => {
  await assert.rejects(work('x', 1000, { signal: AbortSignal.abort(new Error('stop')) }), /stop/);
});
