const longest = ["ổi", "chuối", "cam"].reduce(
  (best, word) => (word.length > best.length ? word : best),
  "",
);
console.log(longest);
