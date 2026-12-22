const original = { tags: ["a"] };
const copy = JSON.parse(JSON.stringify(original));
copy.tags.push("b");
console.log(original.tags, copy.tags);
