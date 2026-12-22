function toTitle(text) {
  const words = [];
  for (const word of text.split(" ")) {
    if (word !== "") {
      words.push(word[0].toUpperCase() + word.slice(1));
    }
  }
  return words.join(" ");
}

console.log(toTitle("học  lập trình"));
