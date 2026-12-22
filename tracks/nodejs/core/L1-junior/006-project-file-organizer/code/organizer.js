import { access, mkdir, readdir, rename } from "node:fs/promises";
import { extname, join } from "node:path";

export function loadRules(env) {
  const list = (text) => text.split(",").map((item) => item.trim().toLowerCase());
  return {
    images: list(env.ORGANIZE_IMAGES ?? ".jpg,.png"),
    documents: list(env.ORGANIZE_DOCUMENTS ?? ".pdf,.txt"),
  };
}

export function planMoves(names, rules) {
  return names.map((name) => {
    const extension = extname(name).toLowerCase();
    const match = Object.entries(rules).find(([, extensions]) => extensions.includes(extension));
    return { name, to: match ? match[0] : "others" };
  });
}

export async function listFiles(folder) {
  const entries = await readdir(folder, { withFileTypes: true });
  return entries
    .filter((entry) => entry.isFile() && !entry.name.startsWith("."))
    .map((entry) => entry.name)
    .sort();
}

async function exists(path) {
  try {
    await access(path);
    return true;
  } catch {
    return false;
  }
}

export async function applyMoves(folder, moves) {
  const skipped = [];
  for (const { name, to } of moves) {
    const target = join(folder, to, name);
    if (await exists(target)) {
      skipped.push(name);
      continue;
    }
    await mkdir(join(folder, to), { recursive: true });
    await rename(join(folder, name), target);
  }
  return skipped;
}
