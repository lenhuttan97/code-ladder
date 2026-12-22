import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { createInterface } from "node:readline";

await writeFile("lines.txt", "a\nb\nc\n");
let count = 0;
for await (const line of createInterface({ input: createReadStream("lines.txt") })) {
  console.log(line);
  count++;
  if (count === 2) break;
}
