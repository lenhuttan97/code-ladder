function countWords(text) {
  const counts = new Map();
  for (const word of text.toLowerCase().split(' ')) {
    counts.set(word, (counts.get(word) ?? 0) + 1);
  }
  return counts;
}

console.log(countWords('Một hai một ba hai một'));
