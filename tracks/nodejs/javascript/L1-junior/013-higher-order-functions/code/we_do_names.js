const raw = [" Lan ", "", "Minh", "   "];

const names = raw
  .map((name) => name.trim())
  .filter((name) => name !== "");

const letters = names.reduce((sum, name) => sum + name.length, 0);

console.log(names, letters);
