import { setTimeout as wait } from 'node:timers/promises';

const start = performance.now();
const tenths = () => `${(Math.floor((performance.now() - start) / 100) / 10).toFixed(1)} s`;

async function order(name) {
  const until = performance.now() + 300;
  while (performance.now() < until);
  console.log(name, 'ready at', tenths());
}

await Promise.all([order('Lan'), order('Minh'), order('Hoa')]);
await wait(0);
