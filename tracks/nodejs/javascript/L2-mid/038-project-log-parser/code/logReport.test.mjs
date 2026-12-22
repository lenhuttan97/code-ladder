import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import { parseLine, parseLines, render, sortByCount, summarise } from './logReport.mjs';

const line = (time, level, service, message) => `2026-03-01T${time}Z ${level} [${service}] ${message}`;

describe('parseLine', () => {
  test('reads every part', () => {
    assert.deepEqual(parseLine(line('01:05:00', 'ERROR', 'mail-out', 'cannot [send]')), {
      date: new Date('2026-03-01T01:05:00Z'),
      level: 'ERROR',
      service: 'mail-out',
      message: 'cannot [send]',
    });
  });

  test('returns null for anything else', () => {
    for (const bad of ['', 'hello', line('01:05:00', 'DEBUG', 'web', 'x'), '2026-13-45T99:00:00Z ERROR [web] x']) {
      assert.equal(parseLine(bad), null, bad);
    }
  });
});

describe('summarise', () => {
  test('counts errors by local hour and by service', () => {
    const text = [
      line('01:59:59', 'ERROR', 'pay', 'order 1 failed'),
      line('02:00:00', 'ERROR', 'pay', 'order 22 failed'),
      line('17:30:00', 'ERROR', 'web', 'down'),
      line('03:00:00', 'INFO', 'web', 'fine'),
      '',
      'garbage',
    ].join('\n');
    const report = summarise(parseLines(text));
    assert.deepEqual([report.total, report.skipped], [4, 1]);
    assert.deepEqual([...report.errorsByHour], [['08', 1], ['09', 1], ['00', 1]]);
    assert.deepEqual([...report.errorsByService], [['pay', 2], ['web', 1]]);
    assert.deepEqual([...report.kinds], ['order # failed', 'down']);
  });

  test('an empty log', () => {
    const report = summarise(parseLines(''));
    assert.equal(report.total, 0);
    assert.match(render(report), /^0 dòng hợp lệ, bỏ qua 0/);
  });
});

test('sortByCount puts the largest first, ties by name', () => {
  assert.deepEqual(sortByCount(new Map([['b', 1], ['a', 1], ['c', 5]])), [['c', 5], ['a', 1], ['b', 1]]);
});
