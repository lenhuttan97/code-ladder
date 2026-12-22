async function load() {
  console.log('B');
  await null;
  console.log('D');
}

console.log('A');
setTimeout(() => console.log('E'), 0);
load();
console.log('C');
