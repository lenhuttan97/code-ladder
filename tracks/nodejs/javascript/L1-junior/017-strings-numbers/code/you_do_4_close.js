function isClose(a, b) {
  return Math.abs(a - b) < 1e-9;
}

console.log(0.1 + 0.2 === 0.3, isClose(0.1 + 0.2, 0.3));
