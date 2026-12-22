import { appendFile, mkdir, readdir, readFile, writeFile } from "node:fs/promises";
import { basename, extname, join } from "node:path";

const folder = join("data", "notes");
await mkdir(folder, { recursive: true });

const file = join(folder, "monday.txt");
await writeFile(file, "Học fs\n");
await appendFile(file, "Học path\n");

const text = await readFile(file, "utf8");
const lines = text.trimEnd().split("\n");
console.log(lines.length, "dòng:", lines);

await writeFile(join(folder, "config.json"), JSON.stringify({ theme: "dark" }));
const config = JSON.parse(await readFile(join(folder, "config.json"), "utf8"));
console.log(config.theme);

for (const name of (await readdir(folder)).sort()) {
  console.log(name, "->", basename(name, extname(name)), extname(name));
}
