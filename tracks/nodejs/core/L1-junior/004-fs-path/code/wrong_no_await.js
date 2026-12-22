import { readFile, writeFile } from "node:fs/promises";

await writeFile("a.txt", "nội dung");
const text = readFile("a.txt", "utf8");
console.log(text);
await text;
