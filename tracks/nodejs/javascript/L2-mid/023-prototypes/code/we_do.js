const defaults = { color: 'xanh', size: 'M' };
const order = Object.create(defaults);
order.size = 'L';

console.log(order.color, order.size);
delete order.size;
console.log(order.size);
