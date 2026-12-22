const priceBetween = (low, high) => (product) => product.price >= low && product.price <= high;
const inCategory = (category) => (product) => product.category === category;
const both = (first, second) => (item) => first(item) && second(item);

const products = [
  { name: 'pen', category: 'office', price: 5 },
  { name: 'chair', category: 'office', price: 90 },
  { name: 'apple', category: 'food', price: 1 },
];

console.log(products.filter(priceBetween(1, 10)).map((p) => p.name));
console.log(products.filter(both(inCategory('office'), priceBetween(1, 10))).map((p) => p.name));
