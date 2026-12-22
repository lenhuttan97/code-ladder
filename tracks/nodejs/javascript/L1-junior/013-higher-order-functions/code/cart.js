const prices = [120000, 45000, 300000, 80000];

const discounted = prices.map((price) => price * 0.9);
console.log(discounted);

const expensive = prices.filter((price) => price >= 100000);
console.log(expensive);

const total = prices.reduce((sum, price) => sum + price, 0);
console.log("Tổng:", total);

const expensiveTotal = prices
  .filter((price) => price >= 100000)
  .map((price) => price * 0.9)
  .reduce((sum, price) => sum + price, 0);
console.log("Món đắt sau giảm:", expensiveTotal);

prices.forEach((price, index) => console.log(`${index + 1}. ${price}`));
