const order = { id: 1, address: { city: 'Hue' } };
const copy = { ...order };
copy.address.city = 'Hanoi';
console.log('original:', order.address.city);

const safe = { ...order, address: { ...order.address, city: 'Da Nang' } };
console.log('original:', order.address.city, '| new:', safe.address.city);
