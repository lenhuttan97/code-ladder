import assert from 'node:assert/strict';
import { test } from 'node:test';
import { camelToSnake, hashtags, maskCard, parseDuration } from './you_do.mjs';

test('hashtags', () => {
  assert.deepEqual(hashtags('Học #javascript và #tiếng_việt! # trống'), ['javascript', 'tiếng_việt']);
  assert.deepEqual(hashtags('không có'), []);
});

test('maskCard', () => {
  assert.equal(maskCard('thẻ 1234-5678-9012-3456.'), 'thẻ **** **** **** 3456.');
  assert.equal(maskCard('mã 12345'), 'mã 12345');
});

test('camelToSnake', () => {
  assert.equal(camelToSnake('createdAtDate'), 'created_at_date');
});

test('parseDuration', () => {
  assert.deepEqual(['1h30m', '45m', '2h'].map(parseDuration), [90, 45, 120]);
  for (const text of ['', '30', '30m1h', 'h']) {
    assert.throws(() => parseDuration(text), TypeError);
  }
});
