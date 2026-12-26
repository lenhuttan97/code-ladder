// Copies the diagrams already made for the long videos into content/scenes/.
// video-engine/ is a local repository, so run this where it exists and commit the result:
//   npm run scenes            (VIDEO_ENGINE overrides ../video-engine)
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

export function parseScenes(storyboard) {
  return storyboard.split(/^## /m).slice(1).flatMap((block) => {
    const type = /^- type: (\S+)/m.exec(block)?.[1];
    if (type !== "board" && type !== "scene-3d") return [];
    const name = block.split("\n")[0];
    let slots;
    try {
      slots = JSON.parse(/^- slots: (\{.*\})\s*$/m.exec(block)[1]);
    } catch (error) {
      throw new Error(`${name}: cannot read slots (${error.message})`);
    }
    const kind = type === "board" ? slots["board.layout"] : slots["scene-3d.model"];
    if (type === "board" && kind !== "flow") return [];
    const slot = (key) => slots[`${type}.${key}`];
    return [{
      kind,
      title: slot("title") ?? "",
      ...(slot("loop") ? { loop: true } : {}),
      items: withSteps(slot("items")),
    }];
  });
}

// Items light up in narration order; items sharing an anchor light up together.
function withSteps(items) {
  const anchors = [];
  return items.map(({ t, s, at }) => {
    if (at && !anchors.includes(at)) anchors.push(at);
    return { t: String(t), ...(s ? { s: String(s) } : {}), step: at ? anchors.indexOf(at) + 1 : 0 };
  });
}

function main() {
  const web = path.resolve(import.meta.dirname, "..");
  const engine = path.resolve(web, process.env.VIDEO_ENGINE ?? "../video-engine");
  const productions = path.join(engine, "productions");
  if (!existsSync(productions)) throw new Error(`No productions folder at ${productions}. Set VIDEO_ENGINE.`);

  const target = path.join(web, "content", "scenes");
  rmSync(target, { recursive: true, force: true });
  let lessons = 0;
  let total = 0;
  for (const file of readdirSync(productions, { recursive: true, encoding: "utf8" }).sort()) {
    const parts = file.split(path.sep);
    if (parts.length !== 4 || parts[3] !== "STORYBOARD-youtube.md") continue;
    const [group, track, lesson] = parts;
    let scenes;
    try {
      scenes = parseScenes(readFileSync(path.join(productions, file), "utf8"));
    } catch (error) {
      throw new Error(`${file}: ${error.message}`);
    }
    if (!scenes.length) continue;
    mkdirSync(path.join(target, group, track), { recursive: true });
    writeFileSync(path.join(target, group, track, `${lesson}.json`), `${JSON.stringify(scenes, null, 1)}\n`);
    lessons += 1;
    total += scenes.length;
  }
  console.log(`${total} scenes in ${lessons} lessons`);
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) main();
