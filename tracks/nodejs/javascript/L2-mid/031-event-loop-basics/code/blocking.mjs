const start = performance.now();
setTimeout(() => {
  const late = performance.now() - start;
  console.log('asked for 10 ms, waited at least 100 ms:', late >= 100);
}, 10);

while (performance.now() - start < 100) {
  // busy: nothing else can run
}
console.log('loop finished');
