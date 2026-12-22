import assert from 'node:assert/strict';
import { test } from 'node:test';
import { mapInOrder, mapWithLimit, retry } from './you_do.mjs';

const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

test('retry stops at the first success', async () => {
  let calls = 0;
  const flaky = async () => {
    calls += 1;
    if (calls < 3) throw new Error('down');
    return 'ok';
  };
  assert.equal(await retry(flaky, { delay: 1 }), 'ok');
  assert.equal(calls, 3);
});

test('retry gives the last error back', async () => {
  let calls = 0;
  await assert.rejects(retry(async () => { throw new Error(`try ${(calls += 1)}`); }, { times: 2, delay: 1 }), /try 2/);
});

test('mapInOrder never overlaps', async () => {
  const log = [];
  await mapInOrder([1, 2], async (n) => {
    log.push(`start ${n}`);
    await wait(2);
    log.push(`end ${n}`);
  });
  assert.deepEqual(log, ['start 1', 'end 1', 'start 2', 'end 2']);
});

test('mapWithLimit keeps order and reaches the limit', async () => {
  let active = 0;
  let busiest = 0;
  const results = await mapWithLimit([5, 1, 3, 1, 2], 2, async (ms) => {
    active += 1;
    busiest = Math.max(busiest, active);
    await wait(ms);
    active -= 1;
    return ms * 10;
  });
  assert.deepEqual(results, [50, 10, 30, 10, 20]);
  assert.equal(busiest, 2);
  assert.deepEqual(await mapWithLimit([], 2, wait), []);
});
