import { addItem, applyDiscount, total } from './cart.mjs';

const empty = [];
const cart = addItem(addItem(empty, { name: 'pen', price: 5 }), { name: 'book', price: 30 });
const cheaper = applyDiscount(cart, 0.1);

console.log(total(cart), total(cheaper), empty.length);
console.log(cart === cheaper, cart[0]);
