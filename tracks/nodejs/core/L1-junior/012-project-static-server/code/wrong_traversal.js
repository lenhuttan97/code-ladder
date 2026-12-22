import { readFile } from "node:fs/promises";
import { join } from "node:path";

const requested = decodeURIComponent("/..%2fpackage.json");
const text = await readFile(join("public", requested), "utf8");
console.log("Đọc được:", JSON.parse(text).name);
