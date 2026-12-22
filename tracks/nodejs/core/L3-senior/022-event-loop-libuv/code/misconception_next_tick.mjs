let ticks = 0;
const start = Date.now();
setTimeout(() => console.log(`timer asked for 0 ms, waited at least 50 ms: ${Date.now() - start >= 50}`), 0);

function again() {
  ticks++;
  if (Date.now() - start < 50) process.nextTick(again);
}
again();
