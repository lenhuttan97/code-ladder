console.log(greet('Lan'));

function greet(name) {
  return `Chào ${name}`;
}

console.log('var before its line:', city);
var city = 'Huế';

try {
  console.log(age);
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
let age = 20;

try {
  add(1, 2);
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
const add = (a, b) => a + b;
console.log(add(1, 2));
