import Cart from './Cart.mjs';
import { TAX_RATE, addTax as withTax } from './price.mjs';
import * as price from './price.mjs';

const cart = new Cart();
cart.add(20000);
cart.add(30000);

console.log(cart.total, withTax(1000), TAX_RATE);
console.log(Object.keys(price));
