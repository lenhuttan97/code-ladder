import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import { availableParallelism, tmpdir } from 'node:os';
import { basename, join } from 'node:path';
import { findDuplicates, hashInParallel, hashSequentially, listFiles } from './hasher.mjs';

const folder = await mkdtemp(join(tmpdir(), 'hash-'));
try {
  const megabyte = 1024 * 1024;
  for (let i = 0; i < 12; i += 1) {
    await writeFile(join(folder, `file-${String(i).padStart(2, '0')}.bin`), Buffer.alloc(24 * megabyte, i % 11));
  }
  const paths = await listFiles(folder);

  const timed = async (run) => {
    const start = performance.now();
    return [await run(), performance.now() - start];
  };
  const [oneByOne, slow] = await timed(() => hashSequentially(paths));
  const [together, fast] = await timed(() => hashInParallel(paths, Math.min(4, availableParallelism())));

  console.log('files:', paths.length, '| same digests:', JSON.stringify(oneByOne) === JSON.stringify(together));
  console.log('duplicates:', findDuplicates(together).map((group) => group.map((path) => basename(path))));
  console.error(`sequential ${slow.toFixed(0)} ms, 4 workers ${fast.toFixed(0)} ms`);
} finally {
  await rm(folder, { recursive: true });
}
