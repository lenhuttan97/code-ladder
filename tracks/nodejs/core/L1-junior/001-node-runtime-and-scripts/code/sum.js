const inputs = process.argv.slice(2);
const numbers = inputs.map(Number);

if (inputs.length === 0 || numbers.some(Number.isNaN)) {
  console.error("Cách dùng: node sum.js <số> <số> ...");
  process.exitCode = 1;
} else {
  const total = numbers.reduce((sum, n) => sum + n, 0);
  console.log(total);
}
