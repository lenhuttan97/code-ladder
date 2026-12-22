import assert from 'node:assert/strict';
import { once } from 'node:events';
import { test } from 'node:test';

import { createApp } from './server.mjs';

async function start(options) {
  const app = createApp({ log: () => {}, ...options });
  app.server.listen(0);
  await once(app.server, 'listening');
  app.get = (path) => fetch(`http://localhost:${app.server.address().port}${path}`);
  return app;
}

test('a dependency that is down makes the app not ready, but still alive', async () => {
  const app = await start({ checks: { database: async () => { throw new Error('down: password=x'); } } });
  const ready = await app.get('/readyz');
  assert.equal(ready.status, 503);
  assert.deepEqual(await ready.json(), { ok: false, reason: 'database' });
  assert.equal((await app.get('/livez')).status, 200);
  await app.shutdown();
});

test('shutdown waits for running requests', async () => {
  const app = await start();
  const slow = app.get('/slow');
  await new Promise((resolve) => setTimeout(resolve, 30));
  await app.shutdown();
  assert.equal((await slow).status, 200);
});

test('shutdown gives up after the timeout', async () => {
  const app = await start();
  const slow = app.get('/slow').then(() => 'answered', () => 'cut off');
  await new Promise((resolve) => setTimeout(resolve, 30));
  await app.shutdown({ timeoutMs: 20 });
  assert.equal(await slow, 'cut off');
});
