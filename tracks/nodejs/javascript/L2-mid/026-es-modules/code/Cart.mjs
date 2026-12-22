import { addTax } from './price.mjs';

export default class Cart {
  #prices = [];

  add(price) {
    this.#prices.push(price);
  }

  get total() {
    return addTax(this.#prices.reduce((sum, price) => sum + price, 0));
  }
}
