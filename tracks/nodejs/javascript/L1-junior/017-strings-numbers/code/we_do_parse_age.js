function parseAge(text) {
  const clean = text.trim();
  const age = Number(clean);
  if (clean === "" || !Number.isInteger(age) || age < 0 || age > 150) {
    return null;
  }
  return age;
}

console.log([" 20 ", "", "hai", "20.5", "200", "0"].map(parseAge));
