import assert from 'node:assert/strict';
import { test } from 'node:test';
import { daysUntil, isRealDate, timeAgo } from './you_do.mjs';

test('daysUntil', () => {
  assert.equal(daysUntil('2026-03-01', '2026-02-27'), 2);
  assert.equal(daysUntil('2028-03-01', '2028-02-28'), 2);
  assert.equal(daysUntil('2026-01-01', '2026-01-02'), -1);
});

test('isRealDate', () => {
  assert.deepEqual(
    ['2026-02-28', '2026-02-29', '2028-02-29', '2026-13-01', '2026-2-1', 'x'].map(isRealDate),
    [true, false, true, false, false, false],
  );
});

test('timeAgo', () => {
  const now = new Date('2026-03-01T12:00:00Z');
  const ago = (ms) => timeAgo(new Date(now - ms), now);
  assert.deepEqual([ago(5_000), ago(3 * 60_000), ago(2 * 3_600_000), ago(24 * 3_600_000)],
    ['5 giây trước', '3 phút trước', '2 giờ trước', 'Hôm qua']);
});
