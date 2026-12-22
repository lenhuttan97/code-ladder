setTimeout(() => console.log('timeout'), 0);
queueMicrotask(() => {
  console.log('micro 1');
  queueMicrotask(() => console.log('micro 2'));
});
console.log('sync');
