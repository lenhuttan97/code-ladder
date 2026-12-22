function lastAny(items: any[]): any {
  return items[items.length - 1];
}

function last<T>(items: readonly T[]): T | undefined {
  return items[items.length - 1];
}

const loose = lastAny(['pen', 'book']);
const exact = last(['pen', 'book']);

console.log(typeof loose, exact?.toUpperCase());
console.log(last([1, 2, 3])?.toFixed(1), last([]));
