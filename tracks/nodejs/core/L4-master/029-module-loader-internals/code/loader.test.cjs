const assert = require('node:assert/strict');
const test = require('node:test');
const { load } = require('./mini_require.cjs');

test('loads JSON', () => {
  assert.equal(load('./package.json', __dirname).name, 'tea');
});

test('names the missing module', () => {
  assert.throws(() => load('./nothing', __dirname), /Cannot find module '.\/nothing'/);
});

test('runs a module once', () => {
  assert.equal(load('./lib/live_once', __dirname), load('./lib/live_once.cjs', __dirname));
  assert.equal(globalThis.timesLoaded, 1);
});
