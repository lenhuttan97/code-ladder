import { setImmediate as nextTurn } from 'node:timers/promises';

async function sumInSlices(count, slice = 1_000_000) {
  let total = 0;
  for (let start = 0; start < count; start += slice) {
    for (let n = start; n < Math.min(count, start + slice); n++) total += n;
    await nextTurn();
  }
  return total;
}

let ticks = 0;
const timer = setInterval(() => { ticks += 1; }, 1);
const total = await sumInSlices(100_000_000);
clearInterval(timer);
console.log(total, 'other work ran in between:', ticks > 5);
