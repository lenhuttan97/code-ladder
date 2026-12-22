const MB = 1024 * 1024;
const before = process.memoryUsage();
const buffers = Array.from({ length: 20 }, () => Buffer.alloc(5 * MB, 1));
const after = process.memoryUsage();
const grew = (key) => Math.round((after[key] - before[key]) / MB);

console.log('buffers:', buffers.length * 5, 'MB');
console.log('heapUsed grew by about', grew('heapUsed'), 'MB');
console.log('arrayBuffers grew by about', grew('arrayBuffers'), 'MB');
console.log('rss grew by more than 90 MB:', grew('rss') > 90);
