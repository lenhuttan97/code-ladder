function average(...numbers) {
  return numbers.reduce((sum, n) => sum + n, 0) / numbers.length;
}

console.log(average(8, 9, 10));
console.log(average(...[4, 6]));
