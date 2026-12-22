const MB = 1024 * 1024;
const used = () => { gc(); return process.memoryUsage().heapUsed / MB; };
const start = used();
let list = Array.from({ length: 2_000_000 }, (_, i) => ({ i }));
const full = used();
list = null;
const end = used();
console.log('heap grew:', full - start > 40, '| came back after release:', end - start < 5);
