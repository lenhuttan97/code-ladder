import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import test from 'node:test';
import { countPrimes } from './primes.mjs';

const addon = createRequire(import.meta.url)('./build/addon.node');

test('C and JavaScript agree', () => {
  for (const limit of [0, 2, 3, 4, 100, 7919, 7920]) {
    assert.equal(addon.countPrimes(limit), countPrimes(limit), String(limit));
  }
});

test('a missing argument is an error, not a crash', () => {
  assert.throws(() => addon.countPrimes(), TypeError);
});
