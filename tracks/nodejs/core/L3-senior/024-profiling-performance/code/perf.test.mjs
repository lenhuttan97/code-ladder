import assert from 'node:assert/strict';
import { test } from 'node:test';

import { percentile } from './percentile.mjs';
import { buildReport, buildReportFast, sample } from './report.mjs';
import { topFunctions } from './top_functions.mjs';

test('the fast version gives the same report', () => {
  const { orders, customers } = sample(300, 40);
  assert.deepEqual(buildReportFast(orders, customers), buildReport(orders, customers));
});

test('percentile', () => {
  const values = Array.from({ length: 100 }, (_, i) => 100 - i);
  assert.deepEqual([1, 50, 99, 100].map((p) => percentile(values, p)), [1, 50, 99, 100]);
  assert.equal(percentile([7], 50), 7);
});

test('topFunctions adds up own time', () => {
  const node = (id, functionName) => ({ id, callFrame: { functionName } });
  const profile = { nodes: [node(1, 'a'), node(2, 'b'), node(3, 'a')], samples: [1, 2, 3], timeDeltas: [10, 30, 60] };
  assert.deepEqual(topFunctions(profile), [{ name: 'a', percent: 70 }, { name: 'b', percent: 30 }]);
});
