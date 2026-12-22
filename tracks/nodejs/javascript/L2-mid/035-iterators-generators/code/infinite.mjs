function* naturals() {
  for (let n = 1; ; n += 1) {
    yield n;
  }
}

const result = naturals()
  .filter((n) => n % 7 === 0)
  .map((n) => n * n)
  .take(3);

console.log([...result]);
