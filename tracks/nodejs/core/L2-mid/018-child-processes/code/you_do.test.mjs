import assert from 'node:assert/strict';
import { test } from 'node:test';
import { linesOf, runAll } from './you_do.mjs';

test('linesOf yields lines while the command runs', async () => {
  const lines = [];
  for await (const line of linesOf('printf', ['a\\nb\\n'])) lines.push(line);
  assert.deepEqual(lines, ['a', 'b']);
});

test('linesOf can stop an endless command early', async () => {
  for await (const line of linesOf('yes', ['trà'])) {
    assert.equal(line, 'trà');
    break;
  }
});

test('linesOf reports failure', async () => {
  const read = async (command) => { for await (const line of linesOf(command, [])) assert.fail(line); };
  await assert.rejects(read('false'), /false exited with code 1/);
  await assert.rejects(read('lenh-khong-co'), { code: 'ENOENT' });
});

test('runAll keeps order', async () => {
  assert.deepEqual(await runAll([['true'], ['false'], ['lenh-khong-co']], 2), [0, 1, 'ENOENT']);
});
