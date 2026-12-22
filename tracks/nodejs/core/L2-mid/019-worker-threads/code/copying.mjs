import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const echo = `
  const { parentPort } = require('node:worker_threads');
  parentPort.on('message', (value) => { value.touched = true; parentPort.postMessage(value); });
`;
const worker = new Worker(echo, { eval: true });

const original = { name: 'Lan', createdAt: new Date(0), tags: new Set(['a']) };
worker.postMessage(original);
const [copy] = await once(worker, 'message');
console.log('original changed:', 'touched' in original, '| copy:', copy);

try {
  worker.postMessage({ greet: () => 'hi' });
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}

const bytes = new Uint8Array(1024);
worker.postMessage({ bytes }, [bytes.buffer]);
console.log('after a transfer the sender has', bytes.byteLength, 'bytes');
await worker.terminate();
