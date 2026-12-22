import { Readable, Transform } from 'node:stream';
import { pipeline } from 'node:stream/promises';

import { slowWriter } from './slow_writer.mjs';

let produced = 0;
function* rows() {
  for (let i = 1; i <= 1000; i++) {
    produced = i;
    yield { id: i, note: 'x'.repeat(1000) };
  }
}

const toCsv = new Transform({
  writableObjectMode: true,
  transform(row, encoding, done) {
    done(null, `${row.id},${row.note}\n`);
  },
});

const target = slowWriter(1);
setTimeout(() => console.log('after 100 ms, rows produced < 500:', produced < 500), 100);
await pipeline(Readable.from(rows()), toCsv, target);
console.log('all rows:', produced, '| longest queue under 70 KiB:', target.longestQueue < 70 * 1024);
