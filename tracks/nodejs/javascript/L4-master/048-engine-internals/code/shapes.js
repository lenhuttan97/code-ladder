// Run with: node --allow-natives-syntax shapes.js
const sameShape = (a, b) => %HaveSameMap(a, b);

const lan = { name: 'Lan', age: 20 };
const minh = { name: 'Minh', age: 30 };
const swapped = { age: 40, name: 'Hoa' };

console.log('same properties, same order: ', sameShape(lan, minh));
console.log('same properties, other order:', sameShape(lan, swapped));

minh.city = 'Hue';
console.log('after adding city to one:    ', sameShape(lan, minh));
lan.city = 'Da Nang';
console.log('after adding city to both:   ', sameShape(lan, minh));

delete lan.age;
console.log('fast properties after delete:', %HasFastProperties(lan));
