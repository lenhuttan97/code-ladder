import assert from 'node:assert/strict';
import test from 'node:test';
import { MemoryCarts, createShop } from './app.mjs';
import { createBalancer } from './balancer.mjs';

test('answers 503 when every server is down', async (t) => {
  const shop = await createShop('only', new MemoryCarts());
  const port = shop.address().port;
  await new Promise((resolve) => shop.close(resolve));
  const balancer = await createBalancer([port]);
  t.after(() => balancer.close());
  const response = await fetch(`http://127.0.0.1:${balancer.address().port}/cart?user=a`, {
    headers: { connection: 'close' },
  });
  assert.equal(response.status, 503);
});
