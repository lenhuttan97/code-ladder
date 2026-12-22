import { monitorEventLoopDelay } from 'node:perf_hooks';
import { setTimeout as sleep } from 'node:timers/promises';

const delay = monitorEventLoopDelay({ resolution: 10 });
delay.enable();
await sleep(200);
const calm = delay.max / 1e6;
delay.reset();
await sleep(50);
const end = Date.now() + 150;
while (Date.now() < end);
await sleep(50);
console.log(`calm: max ${calm.toFixed(0)} ms, with a 150 ms loop: max ${(delay.max / 1e6).toFixed(0)} ms`);
if (delay.max / 1e6 < 100) process.exit(1);
