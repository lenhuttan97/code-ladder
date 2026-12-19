const sentence = "the cat and the dog and the bird";
const counts = new Map();
for (const word of sentence.split(" ")) {
  counts.set(word, (counts.get(word) ?? 0) + 1);
}
for (const word of [...counts.keys()].sort()) {
  console.log(`${word}=${counts.get(word)}`);
}
