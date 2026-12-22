import { readFile, writeFile } from "node:fs/promises";

async function loadCount(path) {
  try {
    return JSON.parse(await readFile(path, "utf8")).count;
  } catch (error) {
    if (error.code === "ENOENT") return 0;
    throw error;
  }
}

async function increase(path) {
  const count = (await loadCount(path)) + 1;
  await writeFile(path, JSON.stringify({ count }));
  return count;
}

console.log(await increase("count.json"), await increase("count.json"));

await writeFile("count.json", "{hỏng");
try {
  await increase("count.json");
} catch (error) {
  console.log(error.name);
}
