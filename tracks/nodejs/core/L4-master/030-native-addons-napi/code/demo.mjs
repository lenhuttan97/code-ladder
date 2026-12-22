import { createRequire } from 'node:module';
import { countPrimes } from './primes.mjs';

const addon = createRequire(import.meta.url)('./build/addon.node');

console.log('C:         ', addon.countPrimes(1000));
console.log('JavaScript:', countPrimes(1000));
try {
  addon.countPrimes('1000');
} catch (error) {
  console.log(error.name, error.code, error.message);
}
