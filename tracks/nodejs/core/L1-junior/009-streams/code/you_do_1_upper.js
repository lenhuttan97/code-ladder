import { createWriteStream } from "node:fs";
import { readFile } from "node:fs/promises";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

async function* upper(source) {
  for await (const chunk of source) {
    yield String(chunk).toUpperCase();
  }
}

await pipeline(Readable.from(["xin ", "chào"]), upper, createWriteStream("upper.txt"));
console.log(await readFile("upper.txt", "utf8"));
