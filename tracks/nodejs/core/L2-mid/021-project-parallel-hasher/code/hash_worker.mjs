// module: worker entry
import { parentPort } from 'node:worker_threads';
import { hashFile } from './hash_file.mjs';

parentPort.on('message', async ({ index, path }) => {
  try {
    parentPort.postMessage({ index, digest: await hashFile(path) });
  } catch (error) {
    parentPort.postMessage({ index, error: error.code ?? error.message });
  }
});
