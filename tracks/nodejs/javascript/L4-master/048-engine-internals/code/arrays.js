// Run with: node --allow-natives-syntax arrays.js
const kind = (array) => {
  const names = [];
  if (%HasSmiElements(array)) names.push('small integers');
  if (%HasDoubleElements(array)) names.push('doubles');
  if (%HasObjectElements(array)) names.push('anything');
  if (%HasHoleyElements(array)) names.push('with holes');
  return names.join(', ');
};

const numbers = [1, 2, 3];
console.log('[1, 2, 3]     ', kind(numbers));
numbers.push(4.5);
console.log('push 4.5      ', kind(numbers));
numbers.push('five');
console.log("push 'five'   ", kind(numbers));
numbers.length = 3;
console.log('back to 3 ints', kind(numbers));
console.log('new Array(3)  ', kind(new Array(3)));
