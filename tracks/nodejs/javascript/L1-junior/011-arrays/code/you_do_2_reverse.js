function reversed(items) {
  const result = [];
  for (let i = items.length - 1; i >= 0; i--) {
    result.push(items[i]);
  }
  return result;
}

const numbers = [1, 2, 3];
console.log(reversed(numbers));
console.log(numbers);
