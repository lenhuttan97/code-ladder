'use strict';

const cart = {
  total: 0,
  add(price) {
    this.total += price;
  },
};

[100, 200].forEach((price) => cart.add(price));
console.log(cart.total);

[300, 400].forEach(cart.add.bind(cart));
console.log(cart.total);
