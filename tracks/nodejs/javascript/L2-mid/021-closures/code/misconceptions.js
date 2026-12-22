const withVar = [];
for (var i = 0; i < 3; i += 1) {
  withVar.push(() => i);
}
console.log('var:', withVar.map((fn) => fn()));

const withLet = [];
for (let j = 0; j < 3; j += 1) {
  withLet.push(() => j);
}
console.log('let:', withLet.map((fn) => fn()));

let shared = 0;
const createBadCounter = () => () => (shared += 1);
const a = createBadCounter();
const b = createBadCounter();
a();
a();
console.log('shared state:', b());

function createCart() {
  const items = ['trà'];
  return { getItems: () => items };
}
const cart = createCart();
cart.getItems().push('added from outside');
console.log('leaked array:', cart.getItems());
