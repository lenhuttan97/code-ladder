import { Transform } from 'node:stream';

/** Split a byte stream into lines, even when a line or a character is cut between two chunks. */
export function splitLines() {
  const decoder = new TextDecoder();
  let rest = '';
  return new Transform({
    readableObjectMode: true,
    transform(chunk, encoding, done) {
      const lines = (rest + decoder.decode(chunk, { stream: true })).split('\n');
      rest = lines.pop();
      for (const line of lines) this.push(line);
      done();
    },
    flush(done) {
      rest += decoder.decode();
      if (rest) this.push(rest);
      done();
    },
  });
}

const bytes = Buffer.from('xin chào\nđơn hàng\ncuối');
const splitter = splitLines();
for (const byte of bytes) splitter.write(Buffer.from([byte]));
splitter.end();
console.log(await splitter.toArray());
