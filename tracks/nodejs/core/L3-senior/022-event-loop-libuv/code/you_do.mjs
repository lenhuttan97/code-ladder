setTimeout(() => console.log('timeout 1'), 0);
setTimeout(() => {
  console.log('timeout 2');
  process.nextTick(() => console.log('tick from timeout 2'));
  Promise.resolve().then(() => console.log('promise from timeout 2'));
}, 0);
setTimeout(() => console.log('timeout 3'), 0);
