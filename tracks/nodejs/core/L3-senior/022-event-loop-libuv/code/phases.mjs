import { readFile } from 'node:fs';

readFile(import.meta.filename, () => {
  console.log('1. poll phase: file is ready');
  setTimeout(() => console.log('5. timers phase'), 0);
  setImmediate(() => console.log('4. check phase'));
  Promise.resolve().then(() => console.log('3. promise'));
  process.nextTick(() => console.log('2. nextTick'));
});
