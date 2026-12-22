// module: the library
import { readdir, stat } from 'node:fs/promises';
import { availableParallelism } from 'node:os';
import { join, relative, sep } from 'node:path';
import { Worker } from 'node:worker_threads';
import { hashFile } from './hash_file.mjs';

export async function listFiles(folder) {
  const entries = await readdir(folder, { recursive: true, withFileTypes: true });
  return entries.filter((entry) => entry.isFile()).map((entry) => join(entry.parentPath, entry.name)).sort();
}

export async function hashSequentially(paths) {
  const results = [];
  for (const path of paths) {
    results.push(await hashFile(path).then((digest) => ({ path, digest }), (error) => ({ path, error: error.code })));
  }
  return results;
}

export async function hashInParallel(paths, size = availableParallelism()) {
  const sizes = await Promise.all(paths.map((path) => stat(path).then((info) => info.size, () => 0)));
  const largestFirst = paths.map((path, index) => index).sort((a, b) => sizes[b] - sizes[a]);
  const results = paths.map((path) => ({ path }));

  await Promise.all(Array.from({ length: Math.min(size, paths.length) }, () => new Promise((resolve, reject) => {
    const worker = new Worker(new URL('./hash_worker.mjs', import.meta.url));
    const giveWork = () => {
      if (largestFirst.length === 0) {
        worker.terminate().then(resolve);
        return;
      }
      const index = largestFirst.shift();
      worker.postMessage({ index, path: paths[index] });
    };
    worker.on('message', ({ index, ...outcome }) => {
      Object.assign(results[index], outcome);
      giveWork();
    });
    worker.on('error', reject);
    giveWork();
  })));
  return results;
}

export function findDuplicates(results) {
  const groups = Map.groupBy(results.filter((result) => result.digest), (result) => result.digest);
  return [...groups.values()].filter((group) => group.length > 1).map((group) => group.map((result) => result.path));
}

/** One line per file, in the format that `sha256sum --check` understands. */
export const formatManifest = (folder, results) =>
  results.filter(({ digest }) => digest)
    .map(({ path, digest }) => `${digest}  ${relative(folder, path).split(sep).join('/')}\n`).join('');
