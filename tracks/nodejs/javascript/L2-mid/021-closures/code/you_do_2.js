function memoize(fn) {
  const results = {};
  return (n) => {
    if (!Object.hasOwn(results, n)) {
      results[n] = fn(n);
    }
    return results[n];
  };
}

let runs = 0;
const square = memoize((n) => {
  runs += 1;
  return n * n;
});

console.log(square(9), square(9), square(4), 'runs:', runs);
