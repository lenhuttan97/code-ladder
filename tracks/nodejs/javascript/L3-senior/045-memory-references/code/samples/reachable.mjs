// Run with --expose-gc. Real programs never call gc() themselves.
const megabytes = () => {
  gc();
  return Math.round(process.memoryUsage().heapUsed / 1024 / 1024 / 10) * 10;
};
const bigList = () => Array.from({ length: 1_000_000 }, (_, i) => ({ i }));

const start = megabytes();
let first = bigList();
let second = first;
console.log('kept by two names :', megabytes() - start > 20);
first = null;
console.log('kept by one name  :', megabytes() - start > 20);
second = null;
console.log('nobody can reach it:', megabytes() - start > 20);
