import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const worker = new Worker(new URL('./prime_worker.mjs', import.meta.url));

let ticks = 0;
const timer = setInterval(() => (ticks += 1), 5);

worker.postMessage(2_000_000);
const [count] = await once(worker, 'message');
clearInterval(timer);
await worker.terminate();

console.log('primes:', count);
console.log('the main thread stayed free:', ticks > 5);
