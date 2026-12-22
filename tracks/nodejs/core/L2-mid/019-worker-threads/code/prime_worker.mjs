// module: the worker
import { parentPort } from 'node:worker_threads';

function countPrimes(limit) {
  let count = 0;
  for (let n = 2; n <= limit; n += 1) {
    let isPrime = true;
    for (let d = 2; d * d <= n; d += 1) {
      if (n % d === 0) {
        isPrime = false;
        break;
      }
    }
    count += isPrime ? 1 : 0;
  }
  return count;
}

parentPort.on('message', (limit) => {
  if (!Number.isInteger(limit)) {
    throw new TypeError(`limit must be a whole number, got ${limit}`);
  }
  parentPort.postMessage(countPrimes(limit));
});
