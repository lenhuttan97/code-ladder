const scores = [3, 1, 2];
const best = scores.sort((a, b) => b - a)[0];
console.log(best, scores);

const again = [3, 1, 2];
console.log(again.toSorted((a, b) => b - a)[0], again);
