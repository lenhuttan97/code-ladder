import { createWriteStream } from "node:fs";
import { readFile } from "node:fs/promises";

const output = createWriteStream("out.txt");
output.write("dữ liệu");
output.end();
console.log("Đọc được:", (await readFile("out.txt", "utf8").catch(() => "chưa có file")) === "dữ liệu" ? "đủ" : "chưa đủ hoặc may rủi");
