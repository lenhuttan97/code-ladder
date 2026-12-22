const first = await import("./price.js");
const second = await import("./price.js");
console.log(first === second);
