import { once } from 'node:events';

import { slowWriter } from './slow_writer.mjs';

const chunk = Buffer.alloc(16 * 1024);

const flooded = slowWriter(1);
const answers = [];
for (let i = 0; i < 50; i++) answers.push(flooded.write(chunk));
flooded.end();
await once(flooded, 'finish');
console.log('write() said stop from chunk', answers.indexOf(false) + 1);
console.log('ignored it, longest queue:', flooded.longestQueue / 1024, 'KiB');

const polite = slowWriter(1);
for (let i = 0; i < 50; i++) {
  if (!polite.write(chunk)) await once(polite, 'drain');
}
polite.end();
await once(polite, 'finish');
console.log('waited for drain, longest queue:', polite.longestQueue / 1024, 'KiB');
console.log('same data:', flooded.received === polite.received);
