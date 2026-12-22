import { parseArgs } from "node:util";
import { applyMoves, listFiles, loadRules, planMoves } from "./organizer.js";

const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: { apply: { type: "boolean", default: false } },
});

const [folder] = positionals;
if (!folder) {
  console.error("Cách dùng: node organize.js <thư mục> [--apply]");
  process.exitCode = 1;
} else {
  const moves = planMoves(await listFiles(folder), loadRules(process.env));
  for (const { name, to } of moves) {
    console.log(`${name} -> ${to}/`);
  }
  if (values.apply) {
    const skipped = await applyMoves(folder, moves);
    console.log(`Đã dời ${moves.length - skipped.length} file, bỏ qua ${skipped.length}`);
  } else {
    console.log("Mới là xem trước. Thêm --apply để dời thật.");
  }
}
