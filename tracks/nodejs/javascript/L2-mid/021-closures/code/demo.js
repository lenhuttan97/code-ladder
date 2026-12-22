function createCounter() {
  let count = 0;
  return () => {
    count += 1;
    return count;
  };
}

const visits = createCounter();
const orders = createCounter();

console.log(visits(), visits(), visits());
console.log(orders());
console.log('count from outside:', typeof count);
