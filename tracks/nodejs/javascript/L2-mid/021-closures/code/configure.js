function createDiscount(percent) {
  return (price) => price - (price * percent) / 100;
}

const memberPrice = createDiscount(10);
const salePrice = createDiscount(50);

console.log(memberPrice(200000), salePrice(200000));
console.log([10000, 20000].map(createDiscount(20)));
