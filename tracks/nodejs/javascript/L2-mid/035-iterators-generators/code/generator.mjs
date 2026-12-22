class Range {
  constructor(from, to) {
    this.from = from;
    this.to = to;
  }

  *[Symbol.iterator]() {
    for (let n = this.from; n <= this.to; n += 1) {
      yield n;
    }
  }
}
console.log([...new Range(1, 4)]);

function* steps() {
  console.log('  start');
  yield 'one';
  console.log('  between');
  yield 'two';
  console.log('  end');
}

const run = steps();
console.log('created');
console.log(run.next());
console.log(run.next());
console.log(run.next());
