import { Transform } from 'node:stream';

/** Exercise 1: let at most `limit` bytes through, then fail. */
export function limitBytes(limit) {
  let seen = 0;
  return new Transform({
    transform(chunk, encoding, done) {
      seen += chunk.length;
      if (seen > limit) done(new Error(`more than ${limit} bytes`));
      else done(null, chunk);
    },
  });
}

/** Exercise 2: process a stream with an async function, one item at a time. */
export async function forEachItem(source, handle) {
  let count = 0;
  for await (const item of source) {
    await handle(item);
    count++;
  }
  return count;
}
