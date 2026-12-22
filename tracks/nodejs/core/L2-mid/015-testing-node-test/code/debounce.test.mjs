import assert from 'node:assert/strict';
import { test } from 'node:test';
import { debounce } from './debounce.mjs';

test('runs once, after the last call', (t) => {
  t.mock.timers.enable({ apis: ['setTimeout'] });
  const search = t.mock.fn();
  const debounced = debounce(search, 300);

  debounced('n');
  t.mock.timers.tick(299);
  debounced('no');
  t.mock.timers.tick(299);
  assert.equal(search.mock.callCount(), 0);

  t.mock.timers.tick(1);
  assert.deepEqual(search.mock.calls.map((call) => call.arguments), [['no']]);
});
