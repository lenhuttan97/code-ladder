import { PassThrough, Readable, Writable } from 'node:stream';
import { pipeline } from 'node:stream/promises';

const failing = () => new Readable({ read() { this.destroy(new Error('disk error')); } });

const source = failing();
const target = new PassThrough();
source.on('error', () => {});
source.pipe(target);
await new Promise((resolve) => setTimeout(resolve, 20));
console.log('pipe: target closed after the error?', target.destroyed);

const target2 = new Writable({ write(chunk, encoding, done) { done(); } });
await pipeline(failing(), target2).catch((error) => console.log('pipeline:', error.message));
console.log('pipeline: target closed after the error?', target2.destroyed);
