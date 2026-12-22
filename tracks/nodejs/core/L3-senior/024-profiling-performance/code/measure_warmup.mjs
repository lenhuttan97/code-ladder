const add = (n) => { let s = 0; for (let i = 0; i < n; i++) s += i % 7; return s; };
const time = () => { const t = performance.now(); add(20_000); return (performance.now() - t) * 1000; };
const first = time();
for (let i = 0; i < 2000; i++) time();
console.log(`first call ${first.toFixed(0)} µs, after warm-up ${time().toFixed(0)} µs`);
