import { spawnSync } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const folder = mkdtempSync(join(tmpdir(), 'tests-'));
const { NODE_TEST_CONTEXT, ...env } = process.env;

function run(label, code) {
  const file = join(folder, 'x.test.mjs');
  writeFileSync(file, `import assert from 'node:assert/strict'; import { test } from 'node:test';\n${code}`);
  const result = spawnSync(process.execPath, ['--test', '--test-reporter=tap', file], { env, encoding: 'utf8' });
  const count = (name) => result.stdout.match(new RegExp(`^# ${name} (\\d+)`, 'm'))[1];
  console.log(`${label}: pass ${count('pass')}, fail ${count('fail')}`);
}

const broken = 'const save = async () => "saved"; ';
run('missing await on rejects', `${broken} test('rejects', () => { assert.rejects(save()).catch(() => {}); });`);
run('with await', `${broken} test('rejects', async () => { await assert.rejects(save()); });`);
run('assertion in a callback nobody waits for', `test('later', () => { setTimeout(() => {}, 1); });`);
run('shared state, second test depends on the first', `
let users = [];
test('adds', () => { users.push('Lan'); assert.equal(users.length, 1); });
test('adds again', () => { users.push('Minh'); assert.equal(users.length, 1); });`);

rmSync(folder, { recursive: true });
