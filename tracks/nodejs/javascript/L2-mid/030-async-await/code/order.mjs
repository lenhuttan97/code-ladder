async function work() {
  console.log('2. inside, before await');
  await null;
  console.log('4. inside, after await');
}

console.log('1. before');
const promise = work();
console.log('3. after the call');
await promise;
console.log('5. finished');
