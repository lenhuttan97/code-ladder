import assert from 'node:assert/strict';
import { test } from 'node:test';
import { repeat, runAll } from './you_do.mjs';

const succeed = (value, delay) => (callback) => setTimeout(() => callback(null, value), delay);
const fail = (message, delay) => (callback) => setTimeout(() => callback(new Error(message)), delay);

test('repeat ticks then finishes once', (t, done) => {
  const ticks = [];
  repeat(3, 1, (count) => ticks.push(count), () => {
    assert.deepEqual(ticks, [1, 2, 3]);
    done();
  });
});

test('runAll keeps the order of tasks', (t, done) => {
  runAll([succeed('slow', 15), succeed('fast', 1)], (error, results) => {
    assert.equal(error, null);
    assert.deepEqual(results, ['slow', 'fast']);
    done();
  });
});

test('runAll reports only the first error', (t, done) => {
  let calls = 0;
  runAll([fail('first', 1), fail('second', 3), succeed('ok', 2)], (error) => {
    calls += 1;
    assert.equal(error.message, 'first');
  });
  setTimeout(() => {
    assert.equal(calls, 1);
    done();
  }, 20);
});

test('runAll with no tasks', (t, done) => {
  runAll([], (error, results) => {
    assert.deepEqual(results, []);
    done();
  });
});
