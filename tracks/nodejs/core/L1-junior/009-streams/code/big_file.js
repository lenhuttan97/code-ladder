import { createReadStream, createWriteStream } from "node:fs";
import { stat } from "node:fs/promises";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";
import { createGzip } from "node:zlib";

function* lines(count) {
  for (let i = 0; i < count; i++) {
    yield "0123456789012345678\n".repeat(1000);
  }
}

await pipeline(Readable.from(lines(1000)), createWriteStream("big.log"));

let chunks = 0;
let bytes = 0;
let largest = 0;
for await (const chunk of createReadStream("big.log")) {
  chunks++;
  bytes += chunk.length;
  largest = Math.max(largest, chunk.length);
}
console.log("Byte:", bytes, "- mảnh lớn nhất:", largest);
console.log("Hơn 300 mảnh:", chunks > 300);

await pipeline(createReadStream("big.log"), createGzip(), createWriteStream("big.log.gz"));
console.log("Nén còn dưới 1%:", (await stat("big.log.gz")).size < bytes / 100);
