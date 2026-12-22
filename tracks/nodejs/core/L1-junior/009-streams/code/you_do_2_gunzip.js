import { createReadStream, createWriteStream } from "node:fs";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";
import { text } from "node:stream/consumers";
import { createGunzip, createGzip } from "node:zlib";

await pipeline(Readable.from(["nội dung"]), createGzip(), createWriteStream("a.gz"));
console.log(await text(createReadStream("a.gz").pipe(createGunzip())));
