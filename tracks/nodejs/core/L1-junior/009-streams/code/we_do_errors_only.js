import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { createInterface } from "node:readline";

await writeFile("app.log", "INFO mở máy\nERROR hết đĩa\nINFO xong\nERROR mất mạng");

const reader = createInterface({ input: createReadStream("app.log") });
let errors = 0;
for await (const line of reader) {
  if (line.startsWith("ERROR")) errors++;
}
console.log("Số lỗi:", errors);
