import { createRequire } from 'node:module';
import { countPrimes } from './primes.mjs';

const addon = createRequire(import.meta.url)('./build/addon.node');

function time(label, work) {
  work();
  const start = performance.now();
  work();
  console.log(`${label} ${(performance.now() - start).toFixed(1)} ms`);
}

time('one big call, JavaScript:  ', () => countPrimes(2_000_000));
time('one big call, C:           ', () => addon.countPrimes(2_000_000));
time('million tiny calls, JavaScript:', () => { for (let i = 0; i < 1e6; i++) countPrimes(5); });
time('million tiny calls, C:         ', () => { for (let i = 0; i < 1e6; i++) addon.countPrimes(5); });
