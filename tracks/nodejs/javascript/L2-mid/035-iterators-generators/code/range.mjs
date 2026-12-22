class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }

  [Symbol.iterator]() {
    let current = this.from;
    const { to } = this;
    return {
      next() {
        if (current > to) {
          return { value: undefined, done: true };
        }
        const value = current;
        current += 1;
        return { value, done: false };
      },
    };
  }
}

const range = new Range(1, 4);
for (const n of range) {
  console.log(n);
}
console.log([...range], Math.max(...range));
const [first, second] = range;
console.log(first, second);
