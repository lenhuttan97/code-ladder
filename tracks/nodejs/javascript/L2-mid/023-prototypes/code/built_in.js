const numbers = [1, 2];

console.log(Object.getPrototypeOf(numbers) === Array.prototype);
console.log(Object.getPrototypeOf(Array.prototype) === Object.prototype);
console.log(Object.getPrototypeOf(Object.prototype));
console.log(Object.hasOwn(numbers, 'map'), Object.hasOwn(Array.prototype, 'map'));
