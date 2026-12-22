import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { WorkerPool } from './pool.mjs';

let pool;
before(() => { pool = new WorkerPool(new URL('./prime_worker.mjs', import.meta.url), 2); });
after(() => pool.close());

test('runs more jobs than workers, results match their jobs', async () => {
  assert.deepEqual(await Promise.all([10, 100, 1000, 2, 1].map((limit) => pool.run(limit))), [4, 25, 168, 1, 0]);
});

test('a failing job rejects and the pool recovers', async () => {
  await assert.rejects(pool.run('abc'), /limit must be a whole number, got abc/);
  await assert.rejects(pool.run('def'), TypeError);
  await assert.rejects(pool.run('ghi'), TypeError);
  assert.equal(await pool.run(10), 4);
});

test('a closed pool refuses work', async () => {
  const closed = new WorkerPool(new URL('./prime_worker.mjs', import.meta.url), 1);
  await closed.close();
  await assert.rejects(closed.run(5), /closed/);
});
