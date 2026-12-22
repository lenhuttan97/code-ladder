import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const code = `
  const { workerData } = require('node:worker_threads');
  const counters = new Int32Array(workerData);
  for (let i = 0; i < 100000; i += 1) {
    counters[0] += 1;
    Atomics.add(counters, 1, 1);
  }
`;
const memory = new SharedArrayBuffer(8);
const workers = Array.from({ length: 4 }, () => new Worker(code, { eval: true, workerData: memory }));
await Promise.all(workers.map((worker) => once(worker, 'exit')));

const [plain, atomic] = new Int32Array(memory);
console.log('Atomics.add is exact:', atomic === 400000);
console.log('plain += can never exceed it:', plain <= 400000);
