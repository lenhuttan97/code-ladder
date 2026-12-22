import { EventEmitter } from 'node:events';

import { Report } from '../app.mjs';
import { isLeaking, probe } from '../probe.mjs';

// The cache is limited now, but the listener is still there.
const prices = new EventEmitter().setMaxListeners(0);
const cache = new Map();
const memory = probe((i) => {
  const report = new Report(i);
  cache.set(i, report);
  if (cache.size > 50) cache.delete(cache.keys().next().value);
  prices.on('change', () => { report.stale = true; });
});
console.log('cache limited, still leaking?', isLeaking(memory), '| cache size:', cache.size);
