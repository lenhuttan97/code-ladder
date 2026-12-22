import { Writable } from 'node:stream';
import { setTimeout as sleep } from 'node:timers/promises';

/** A destination that needs `ms` for every chunk and remembers the longest queue it had. */
export function slowWriter(ms, options = {}) {
  const writer = new Writable({
    ...options,
    async write(chunk, encoding, done) {
      writer.longestQueue = Math.max(writer.longestQueue, writer.writableLength);
      await sleep(ms);
      writer.received += chunk.length;
      done();
    },
  });
  writer.longestQueue = 0;
  writer.received = 0;
  return writer;
}
