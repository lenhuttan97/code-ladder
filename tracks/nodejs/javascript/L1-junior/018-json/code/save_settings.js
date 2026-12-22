const settings = {
  theme: "dark",
  sizes: [14, 18],
  owner: null,
  draft: undefined,
  reset() {},
};

const text = JSON.stringify(settings);
console.log(text);
console.log(typeof text, text.length);

const loaded = JSON.parse(text);
loaded.theme = "light";
console.log(loaded.sizes[1] + 1, settings.theme);

console.log(JSON.stringify({ a: 1, b: [2] }, null, 2));
