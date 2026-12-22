import { readFile, writeFile } from "node:fs/promises";

await writeFile("a.txt", "abc");
console.log(await readFile("a.txt"));
