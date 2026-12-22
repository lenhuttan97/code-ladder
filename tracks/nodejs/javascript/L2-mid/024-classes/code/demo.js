class Product {
  #price;

  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  get price() {
    return this.#price;
  }

  set price(value) {
    if (!(value > 0)) {
      throw new RangeError(`price must be positive, got ${value}`);
    }
    this.#price = value;
  }

  label() {
    return `${this.name}: ${this.#price}`;
  }

  static compareByPrice(a, b) {
    return a.price - b.price;
  }
}

const tea = new Product('Trà', 30000);
const cake = new Product('Bánh', 25000);

console.log(tea.label());
console.log([tea, cake].sort(Product.compareByPrice).map((product) => product.name));

try {
  tea.price = -1;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
console.log('still', tea.price, '| visible keys:', Object.keys(tea));
