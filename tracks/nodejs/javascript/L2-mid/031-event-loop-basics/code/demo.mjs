console.log('1. sync');

setTimeout(() => console.log('5. timeout (macrotask)'), 0);

Promise.resolve()
  .then(() => console.log('3. first then (microtask)'))
  .then(() => console.log('4. second then (microtask)'));

console.log('2. sync');
