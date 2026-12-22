function countItems(items) {
  const counts = {};
  for (const item of items) {
    counts[item] = (counts[item] ?? 0) + 1;
  }
  return counts;
}

const counts = countItems(["phở", "bún", "phở"]);
const popular = Object.entries(counts)
  .filter(([name, count]) => count >= 2)
  .map(([name]) => name);

console.log(counts, popular);
