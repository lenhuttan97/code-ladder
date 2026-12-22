import { setTimeout as wait } from 'node:timers/promises';

const start = performance.now();
const tenths = () => `${(Math.floor((performance.now() - start) / 100) / 10).toFixed(1)} s`;

async function order(name) {
  await wait(300);
  console.log(name, 'ready at', tenths());
}

await Promise.all([order('Lan'), order('Minh'), order('Hoa')]);
