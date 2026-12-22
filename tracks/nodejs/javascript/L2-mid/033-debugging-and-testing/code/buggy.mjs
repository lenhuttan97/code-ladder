export function average(scores) {
  let total = 0;
  for (let i = 1; i < scores.length; i += 1) {
    total += scores[i];
  }
  return total / scores.length;
}

console.log(average([10, 8, 6]));
