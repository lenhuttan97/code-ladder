import assert from 'node:assert/strict';
import { test } from 'node:test';

import { auditLock } from './auditLock.mjs';
import { pickSettings, safeMerge } from './safe_merge.mjs';

test('safeMerge does not touch Object.prototype', () => {
  for (const text of ['{"__proto__": {"bad": 1}}', '{"constructor": {"prototype": {"bad": 1}}}', '{"a": {"__proto__": {"bad": 1}}}']) {
    safeMerge({}, JSON.parse(text));
    assert.equal({}.bad, undefined);
  }
  assert.deepEqual(safeMerge({ a: { x: 1 } }, { a: { y: 2 }, list: [1] }), { a: { x: 1, y: 2 }, list: [1] });
});

test('pickSettings ignores unknown fields', () => {
  assert.deepEqual(pickSettings({ theme: 'dark', isAdmin: true, fontSize: '9' }), { theme: 'dark' });
});

test('auditLock accepts a normal package', () => {
  assert.deepEqual(auditLock({ packages: { '': {}, 'node_modules/a': { resolved: 'https://registry.npmjs.org/a/-/a-1.0.0.tgz', integrity: 'x' } } }), []);
});
