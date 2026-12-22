function Product(name, price) {
  this.name = name;
  this.price = price;
}

Product.prototype.label = function () {
  return `${this.name}: ${this.price}`;
};

const tea = new Product('Trà', 30000);
const cake = new Product('Bánh', 45000);

console.log(tea.label(), '|', cake.label());
console.log('one shared function:', tea.label === cake.label);
console.log('prototype:', Object.getPrototypeOf(tea) === Product.prototype, tea instanceof Product);
