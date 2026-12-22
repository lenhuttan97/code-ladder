import assert from 'node:assert/strict';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import { test } from 'node:test';

import { slowWriter } from './slow_writer.mjs';
import { splitLines } from './we_do.mjs';
import { forEachItem, limitBytes } from './youDo.mjs';

test('splitLines does not depend on chunk borders', async () => {
  for (const size of [1, 2, 3, 5, 100]) {
    const bytes = Buffer.from('một\n\nhai ba\n');
    const chunks = Array.from({ length: Math.ceil(bytes.length / size) }, (_, i) => bytes.subarray(i * size, (i + 1) * size));
    assert.deepEqual(await Readable.from(chunks).pipe(splitLines()).toArray(), ['một', '', 'hai ba']);
  }
});

test('limitBytes stops the pipeline', async () => {
  const target = slowWriter(0);
  await assert.rejects(pipeline(Readable.from([Buffer.alloc(5), Buffer.alloc(6)]), limitBytes(10), target), /more than 10/);
  assert.ok(target.destroyed);
  await pipeline(Readable.from([Buffer.alloc(10)]), limitBytes(10), slowWriter(0));
});

test('forEachItem does not read far ahead', async () => {
  let produced = 0;
  function* source() { for (let i = 0; i < 100; i++) { produced++; yield i; } }
  const ahead = [];
  let handled = 0;
  assert.equal(await forEachItem(Readable.from(source()), async () => { ahead.push(produced - ++handled); }), 100);
  assert.ok(Math.max(...ahead) <= 20);
});
