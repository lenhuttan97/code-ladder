function sum(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total;
}

function max(numbers) {
  let largest = numbers[0];
  for (const number of numbers) {
    if (number > largest) {
      largest = number;
    }
  }
  return largest;
}

console.log(sum([3, 8, 5]), max([3, 8, 5]));
console.log(sum([]), max([]));
console.log(max([-4, -2]));
