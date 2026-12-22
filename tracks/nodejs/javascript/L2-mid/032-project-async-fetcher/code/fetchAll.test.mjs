import assert from 'node:assert/strict';
import { test } from 'node:test';
import { setTimeout as wait } from 'node:timers/promises';
import { TimeoutError, fetchAll } from './fetchAll.mjs';

const source = (name, load) => ({ name, load });

test('keeps input order even when later sources finish first', async () => {
  const finished = [];
  const results = await fetchAll([source('slow', () => wait(20, 1)), source('fast', () => wait(1, 2))], {
    onDone: ({ name }) => finished.push(name),
  });
  assert.deepEqual(results.map(({ value }) => value), [1, 2]);
  assert.deepEqual(finished, ['fast', 'slow']);
});

test('one failure does not lose the others', async () => {
  const results = await fetchAll(
    [source('bad', async () => { throw new Error('down'); }), source('good', async () => 'ok')],
    { retries: 2 },
  );
  assert.deepEqual(results.map(({ ok, attempts }) => [ok, attempts]), [[false, 3], [true, 1]]);
  assert.equal(results[0].error.message, 'down');
});

test('uses the limit, no more and no less', async () => {
  let active = 0;
  let busiest = 0;
  const load = async () => {
    active += 1;
    busiest = Math.max(busiest, active);
    await wait(3);
    active -= 1;
  };
  await fetchAll(Array.from({ length: 7 }, (_, i) => source(`s${i}`, load)), { limit: 3 });
  assert.equal(busiest, 3);
});

test('a timeout aborts the call', async () => {
  let aborted = false;
  const load = (signal) => {
    signal.addEventListener('abort', () => { aborted = true; });
    return wait(5000, null, { signal });
  };
  const [result] = await fetchAll([source('stuck', load)], { timeout: 5, retries: 0 });
  assert.ok(result.error instanceof TimeoutError);
  assert.ok(aborted);
});

test('no sources', async () => {
  assert.deepEqual(await fetchAll([]), []);
});
