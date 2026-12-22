import { readFile, writeFile } from "node:fs/promises";

await writeFile("a.txt", "xin chào");
const text = await readFile("a.txt", "utf8");
await writeFile("b.txt", text.toUpperCase());
console.log(await readFile("b.txt", "utf8"));
