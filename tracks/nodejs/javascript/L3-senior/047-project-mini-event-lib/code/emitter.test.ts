import assert from 'node:assert/strict';
import { test } from 'node:test';

import { Emitter } from './emitter.ts';
import { waitFor } from './you_do.ts';

const setup = () => {
  const calls: string[] = [];
  return { emitter: new Emitter<{ x: string; y: number }>(), calls };
};

test('listeners run in order with the payload', () => {
  const { emitter, calls } = setup();
  emitter.on('x', (text) => calls.push(`1${text}`));
  emitter.on('x', (text) => calls.push(`2${text}`));
  assert.equal(emitter.emit('x', 'a'), 2);
  assert.deepEqual(calls, ['1a', '2a']);
  assert.equal(emitter.emit('y', 1), 0);
});

test('a listener can remove itself without skipping the next one', () => {
  const { emitter, calls } = setup();
  const stop = emitter.on('x', () => { calls.push('first'); stop(); });
  emitter.on('x', () => calls.push('second'));
  emitter.emit('x', '');
  emitter.emit('x', '');
  assert.deepEqual(calls, ['first', 'second', 'second']);
});

test('one failing listener does not stop the others', () => {
  const { emitter, calls } = setup();
  emitter.on('x', () => { throw new Error('bad'); });
  emitter.on('x', () => calls.push('still runs'));
  assert.throws(() => emitter.emit('x', ''), (error: AggregateError) => error.errors[0].message === 'bad');
  assert.deepEqual(calls, ['still runs']);
});

test('once, signal and off all release the listener', () => {
  const { emitter } = setup();
  const controller = new AbortController();
  emitter.on('x', () => {}, { once: true });
  emitter.on('x', () => {}, { signal: controller.signal });
  emitter.emit('x', '');
  assert.equal(emitter.listenerCount('x'), 1);
  controller.abort();
  assert.equal(emitter.listenerCount('x'), 0);
  emitter.on('x', () => {}, { signal: controller.signal });
  assert.equal(emitter.listenerCount('x'), 0);
});

test('waitFor resolves once with the next payload', async () => {
  const { emitter } = setup();
  const next = waitFor(emitter, 'y');
  emitter.emit('y', 7);
  emitter.emit('y', 8);
  assert.equal(await next, 7);
  assert.equal(emitter.listenerCount('y'), 0);
});
