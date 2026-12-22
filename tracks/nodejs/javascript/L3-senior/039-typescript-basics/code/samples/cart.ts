function totalPrice(prices: number[], discount: number): number {
  return prices.reduce((total, price) => total + price, 0) * (1 - discount);
}

console.log(totalPrice([5, 30], '0.1'));
console.log(totalPrice([5, 30]));
console.log(totalPrice([5, 30], 0.1).toUppercase());
