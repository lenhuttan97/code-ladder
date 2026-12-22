import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { after, before, test } from 'node:test';
import { findDuplicates, formatManifest, hashInParallel, hashSequentially, listFiles } from './hasher.mjs';

let folder;
const sha256 = (text) => createHash('sha256').update(text).digest('hex');

before(() => {
  folder = mkdtempSync(join(tmpdir(), 'hasher-'));
  mkdirSync(join(folder, 'sub'));
  writeFileSync(join(folder, 'a.txt'), 'trà');
  writeFileSync(join(folder, 'empty.txt'), '');
  writeFileSync(join(folder, 'sub', 'b.txt'), 'trà');
});
after(() => rmSync(folder, { recursive: true }));

test('hashes nested files and keeps the input order', async () => {
  const paths = await listFiles(folder);
  const expected = [sha256('trà'), sha256(''), sha256('trà')];
  assert.deepEqual((await hashInParallel(paths, 2)).map((r) => r.digest), expected);
  assert.deepEqual(await hashInParallel(paths, 8), await hashSequentially(paths));
});

test('one unreadable file does not stop the others', async () => {
  const [missing, good] = await hashInParallel([join(folder, 'nope'), join(folder, 'a.txt')], 1);
  assert.equal(missing.error, 'ENOENT');
  assert.equal(good.digest, sha256('trà'));
});

test('finds duplicates', async () => {
  const groups = findDuplicates(await hashInParallel(await listFiles(folder)));
  assert.deepEqual(groups, [[join(folder, 'a.txt'), join(folder, 'sub', 'b.txt')]]);
});

test('no files', async () => {
  assert.deepEqual(await hashInParallel([]), []);
});

test('sha256sum accepts the manifest', async () => {
  const manifest = formatManifest(folder, await hashInParallel(await listFiles(folder)));
  const output = execFileSync('sha256sum', ['--check', '-'], { cwd: folder, input: manifest, encoding: 'utf8' });
  assert.equal(output.match(/: OK/g).length, 3);
});
