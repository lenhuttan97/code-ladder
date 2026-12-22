import { mkdir, readdir, stat, writeFile } from "node:fs/promises";
import { join } from "node:path";

await mkdir("sizes", { recursive: true });
await writeFile(join("sizes", "x.txt"), "abc");
await writeFile(join("sizes", "y.txt"), "abcde");
for (const name of (await readdir("sizes")).sort()) {
  console.log(name, (await stat(join("sizes", name))).size);
}
