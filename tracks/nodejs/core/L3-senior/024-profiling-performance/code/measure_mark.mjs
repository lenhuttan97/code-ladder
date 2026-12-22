import { performance, PerformanceObserver } from 'node:perf_hooks';
import { setTimeout as sleep } from 'node:timers/promises';

const seen = [];
new PerformanceObserver((list) => seen.push(...list.getEntries())).observe({ type: 'measure' });

async function step(name, work) {
  const start = performance.now();
  try {
    return await work();
  } finally {
    performance.measure(name, { start });
  }
}

await step('load orders', () => sleep(40));
await step('render', () => sleep(10));
await sleep(5);
for (const { name, duration } of seen) console.log(`${name}: ${duration.toFixed(0)} ms`);
