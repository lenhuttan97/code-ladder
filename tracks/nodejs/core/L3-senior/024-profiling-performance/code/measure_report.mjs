import { buildReport, buildReportFast, sample } from './report.mjs';

function median(fn, runs = 9) {
  const times = [];
  for (let i = 0; i < runs; i++) {
    const start = performance.now();
    fn();
    times.push(performance.now() - start);
  }
  return times.sort((a, b) => a - b)[Math.floor(runs / 2)];
}

for (const size of [500, 1000, 2000, 4000]) {
  const { orders, customers } = sample(size, size);
  const slow = median(() => buildReport(orders, customers));
  const fast = median(() => buildReportFast(orders, customers));
  console.log(`${size} orders: slow ${slow.toFixed(2)} ms, fast ${fast.toFixed(2)} ms`);
}
