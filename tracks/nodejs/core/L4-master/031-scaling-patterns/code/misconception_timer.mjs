const sent = [];
const instances = ['shop-1', 'shop-2', 'shop-3'];
for (const name of instances) sent.push(`daily report from ${name}`);
console.log(sent);

const locks = new Set();
const takeLock = (key) => !locks.has(key) && Boolean(locks.add(key));
console.log(instances.filter(() => takeLock('daily-report:2026-12-22')));
