let ticks = 0;
const timer = setInterval(() => (ticks += 1), 1);

async function heavy() {
  const start = performance.now();
  while (performance.now() - start < 50) {
    // async does not make this part asynchronous
  }
}
await heavy();
console.log('ticks during an async but busy function:', ticks);

let rounds = 0;
async function starve() {
  const start = performance.now();
  while (performance.now() - start < 50) {
    await null;
    rounds += 1;
  }
}
await starve();
clearInterval(timer);
console.log('await null ran many rounds:', rounds > 100, '| ticks still:', ticks);
