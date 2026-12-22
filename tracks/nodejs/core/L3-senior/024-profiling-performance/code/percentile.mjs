export function percentile(values, p) {
  const sorted = [...values].sort((a, b) => a - b);
  return sorted[Math.max(0, Math.ceil((p / 100) * sorted.length) - 1)];
}

const times = [...Array(95).fill(20), ...Array(5).fill(900)];
const mean = times.reduce((sum, t) => sum + t, 0) / times.length;
console.log({ mean, p50: percentile(times, 50), p95: percentile(times, 95), p99: percentile(times, 99) });
