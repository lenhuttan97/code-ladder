function topScores(scores, count) {
  return scores.toSorted((a, b) => b - a).slice(0, count);
}

function insertAfter(items, target, value) {
  const index = items.indexOf(target);
  if (index === -1) {
    return items.slice();
  }
  return items.toSpliced(index + 1, 0, value);
}

const scores = [9, 10, 7, 8];
console.log(topScores(scores, 2), scores);
console.log(insertAfter(["a", "c"], "a", "b"));
console.log(insertAfter(["a", "c"], "z", "b"));
