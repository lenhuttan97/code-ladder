// Copies the diagrams already made for the long videos into content/scenes/.
// video-engine/ is a local repository, so run this where it exists and commit the result:
//   npm run scenes            (VIDEO_ENGINE overrides ../video-engine)
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

// The narration only serves to find the right lesson section; it is never written out.
// `picked` maps a scene title to a lesson heading, for videos that run in another order than the lesson.
export function parseScenes(storyboard, lessonBody = "", picked = {}) {
  const blocks = storyboard.split(/^## /m).slice(1);
  const scenes = blocks.flatMap((block, index) => {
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
    const narration = /^- voiceover: (.*)$/m.exec(block)?.[1] ?? "";
    const words = [slot("title"), narration, ...(slot("items") ?? []).flatMap((i) => [i.t, i.s])].join(" ");
    return [{ words, scene: {
      kind,
      title: slot("title") ?? "",
      ...(slot("loop") ? { loop: true } : {}),
      ...steps(slot("items"), slot("tags") ?? []),
      ...(slot("note") ? { note: String(slot("note")) } : {}),
      // Videos pause on a clock after a question; what follows answers it.
      ...(/đáp án/i.test(`${slot("kicker")} ${slot("title")}`) || /^- hold: .*clock/m.test(blocks[index - 1] ?? "")
        ? { answer: true } : {}),
    } }];
  });
  const all = sectionsOf(lessonBody);
  const sections = place(scenes.map((s) => s.words), all);
  for (const [title, heading] of Object.entries(picked)) {
    const i = scenes.findIndex(({ scene }) => scene.title === title);
    const found = all.find((s) => s.heading === heading);
    if (i < 0 || !found) throw new Error(`scene-sections.json: no ${i < 0 ? `scene "${title}"` : `section "${heading}"`}`);
    sections[i] = { heading, n: found.n };
  }
  return scenes.map(({ scene }, i) => (sections[i] ? { ...scene, section: sections[i] } : scene));
}

// Lesson sections by heading, skipping "Mục tiêu": it names every topic and would attract them all.
function sectionsOf(body) {
  const sections = [];
  const seen = new Map();
  let fence = false;
  for (const line of body.split("\n")) {
    if (/^\s*(```|~~~)/.test(line)) fence = !fence;
    const heading = fence ? null : /^#{1,6}\s+(.*)$/.exec(line);
    if (heading) {
      const text = heading[1].replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/`|\*\*/g, "").trim();
      seen.set(text, (seen.get(text) ?? 0) + 1);
      sections.push({ heading: text, n: seen.get(text), text: `${text}\n` });
    } else if (sections.length) {
      sections.at(-1).text += `${line}\n`;
    }
  }
  return sections.filter((s) => s.heading !== "Mục tiêu");
}

function features(text) {
  const words = text.toLowerCase().match(/[\p{L}\p{M}\p{N}_]+/gu) ?? [];
  return new Set([...words, ...words.slice(1).map((word, i) => `${words[i]} ${word}`)]);
}

// Videos follow the lesson, so pick the best sections overall with an order that never goes back.
function place(scenes, sections) {
  if (!sections.length) return [];
  const bags = sections.map((s) => features(s.text));
  const df = new Map();
  for (const bag of bags) for (const f of bag) df.set(f, (df.get(f) ?? 0) + 1);
  const weight = (f) => Math.log(1 + bags.length / (df.get(f) ?? bags.length));
  const size = bags.map((bag) => Math.sqrt([...bag].reduce((sum, f) => sum + weight(f) ** 2, 0)) || 1);

  let best = bags.map(() => 0);
  const from = scenes.map((words) => {
    const wanted = [...features(words)];
    let lead = 0;
    const back = [];
    best = bags.map((bag, j) => {
      if (best[j] > best[lead]) lead = j;
      back[j] = lead;
      return best[lead] + wanted.reduce((sum, f) => sum + (bag.has(f) ? weight(f) ** 2 : 0), 0) / size[j];
    });
    return back;
  });

  let j = best.indexOf(Math.max(...best));
  const chosen = [];
  for (let i = scenes.length - 1; i >= 0; i -= 1) {
    chosen[i] = { heading: sections[j].heading, n: sections[j].n };
    j = from[i][j];
  }
  return chosen;
}

// Items and name tags light up in narration order; those sharing an anchor light up together.
function steps(items, tags) {
  const anchors = [];
  const step = (at) => {
    if (!at) return 0;
    if (!anchors.includes(at)) anchors.push(at);
    return anchors.indexOf(at) + 1;
  };
  const placed = items.map(({ t, s, at, c }) => ({ t: String(t), ...(s ? { s: String(s) } : {}), step: step(at), ...(c ? { c: String(c) } : {}) }));
  const named = tags.map(({ t, on, at }) => ({ t: String(t), on: Number(on), step: step(at) }));
  return { items: placed, ...(named.length ? { tags: named } : {}) };
}

function lessonBody(web, group, track, lesson) {
  const dir = path.join(web, "..", "tracks", group, track);
  const level = readdirSync(dir).find((name) => existsSync(path.join(dir, name, lesson, "lesson.md")));
  if (!level) throw new Error("no lesson.md for this production");
  return readFileSync(path.join(dir, level, lesson, "lesson.md"), "utf8").replace(/^---[\s\S]*?\n---/, "");
}

function main() {
  const web = path.resolve(import.meta.dirname, "..");
  const engine = path.resolve(web, process.env.VIDEO_ENGINE ?? "../video-engine");
  const productions = path.join(engine, "productions");
  if (!existsSync(productions)) throw new Error(`No productions folder at ${productions}. Set VIDEO_ENGINE.`);

  const picked = JSON.parse(readFileSync(path.join(web, "content", "scene-sections.json"), "utf8"));
  // Read everything before replacing the folder, so one bad storyboard loses nothing.
  const found = [];
  for (const file of readdirSync(productions, { recursive: true, encoding: "utf8" }).sort()) {
    const parts = file.split(path.sep);
    if (parts.length !== 4 || parts[3] !== "STORYBOARD-youtube.md") continue;
    const [group, track, lesson] = parts;
    let scenes;
    try {
      const key = `${group}/${track}/${lesson}`;
      scenes = parseScenes(readFileSync(path.join(productions, file), "utf8"), lessonBody(web, group, track, lesson), picked[key]);
      delete picked[key];
    } catch (error) {
      throw new Error(`${file}: ${error.message}`);
    }
    if (scenes.length) found.push({ group, track, lesson, scenes });
  }
  if (Object.keys(picked).length) throw new Error(`scene-sections.json: no storyboard for ${Object.keys(picked).join(", ")}`);
  if (!found.length) throw new Error(`No scenes under ${productions}; content/scenes is left as it was.`);

  const target = path.join(web, "content", "scenes");
  rmSync(target, { recursive: true, force: true });
  for (const { group, track, lesson, scenes } of found) {
    mkdirSync(path.join(target, group, track), { recursive: true });
    writeFileSync(path.join(target, group, track, `${lesson}.json`), `${JSON.stringify(scenes, null, 1)}\n`);
  }
  console.log(`${found.reduce((sum, f) => sum + f.scenes.length, 0)} scenes in ${found.length} lessons`);
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) main();
