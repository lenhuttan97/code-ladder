const start = performance.now();
setTimeout(() => {
  const waited = performance.now() - start;
  console.log('asked for 10 ms, waited at least 200 ms:', waited >= 200);
}, 10);

while (performance.now() - start < 200);
console.log('loop finished');
