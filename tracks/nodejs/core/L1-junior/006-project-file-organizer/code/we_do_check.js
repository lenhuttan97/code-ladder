import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { applyMoves, listFiles, loadRules, planMoves } from "./organizer.js";

async function organize(folder) {
  const moves = planMoves(await listFiles(folder), loadRules({}));
  return await applyMoves(folder, moves);
}

await mkdir("box", { recursive: true });
await writeFile(join("box", "a.txt"), "bản cũ");
console.log("Bỏ qua:", await organize("box"));

await writeFile(join("box", "a.txt"), "bản mới");
console.log("Bỏ qua:", await organize("box"));
console.log(await readFile(join("box", "documents", "a.txt"), "utf8"));
console.log(await listFiles("box"));
