Array.prototype.last = function () {
  return this.length;
};

const cart = ['tea', 'milk'];
console.log('our library:', cart.last());

for (const index in cart) console.log('for...in sees', index);
