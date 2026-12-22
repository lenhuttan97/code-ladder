import { readFile, writeFile } from "node:fs/promises";

const names = ["1.txt", "2.txt", "3.txt"];
await Promise.all(["a", "bb", "ccc"].map((text, i) => writeFile(names[i], text)));
const texts = await Promise.all(names.map((name) => readFile(name, "utf8")));
console.log(texts.join("").length);
