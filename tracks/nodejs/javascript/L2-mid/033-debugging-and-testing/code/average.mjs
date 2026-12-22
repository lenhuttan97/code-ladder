// module: the fixed version, used by the tests
export function average(scores) {
  if (scores.length === 0) {
    throw new RangeError('average needs at least one score');
  }
  let total = 0;
  for (const score of scores) {
    total += score;
  }
  return total / scores.length;
}
