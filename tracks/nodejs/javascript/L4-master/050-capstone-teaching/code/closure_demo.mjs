function makeCounter() {
  let count = 0;
  return () => ++count;
}

const shopA = makeCounter();
const shopB = makeCounter();
console.log(shopA(), shopA(), shopA());
console.log(shopB());
