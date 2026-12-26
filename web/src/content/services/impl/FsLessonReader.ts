import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import matter from "gray-matter";
import { tiktokUrl, youtubeId } from "../../../lib/video";
import type { CodeFile, Level, LessonSource, QuizItem, Scene } from "../../types";
import type { LessonReader } from "../lessonReader";

const MAX_CODE_BYTES = 50 * 1024;
const SKIPPED_DIRS = new Set(["expected", "__pycache__", "node_modules", "target", "build"]);
// Dot entries are skipped, except the Git files that some lessons are about.
const KEPT_DOT_ENTRIES = new Set([".github", ".githooks", ".gitignore"]);
const SOLUTION = /you_?do|(^|\/)(test_)?(answers?|solutions?)[\w-]*\./i;
const SOLUTION_HEADER = /solutions for/i;
const STATUSES = new Set(["draft", "verified", "scripted", "recorded", "published"]);
const LANGUAGES: Record<string, string> = {
  py: "python", java: "java", js: "javascript", mjs: "javascript", cjs: "javascript", ts: "typescript",
  jsx: "jsx", tsx: "tsx", sql: "sql", sh: "bash", json: "json", html: "html", css: "css",
  xml: "xml", yml: "yaml", yaml: "yaml", toml: "toml", md: "markdown",
};

export class FsLessonReader implements LessonReader {
  constructor(private readonly repoRoot: string) {}

  readAll(): LessonSource[] {
    const lessons: LessonSource[] = [];
    const tracks = path.join(this.repoRoot, "tracks");
    for (const group of directories(tracks)) {
      for (const track of directories(path.join(tracks, group))) {
        for (const levelDir of directories(path.join(tracks, group, track))) {
          for (const folder of directories(path.join(tracks, group, track, levelDir))) {
            const lesson = this.readLesson(group, track, levelDir, folder);
            if (lesson) lessons.push(lesson);
          }
        }
      }
    }
    if (!lessons.length) throw new Error(`No lessons found under ${tracks}`);
    return lessons;
  }

  private readLesson(group: string, track: string, levelDir: string, folder: string): LessonSource | null {
    const dir = path.join(this.repoRoot, "tracks", group, track, levelDir, folder);
    const file = path.join(dir, "lesson.md");
    if (!existsSync(file)) return null;

    const name = /^(\d{3})-(.+)$/.exec(folder);
    const level = /^(L[0-4])-/.exec(levelDir);
    if (!name || !level) throw new Error(`Unexpected lesson folder name: ${dir}`);

    try {
      const { data, content } = matter(readFileSync(file, "utf8"));
      for (const field of ["title", "level", "status"]) {
        if (typeof data[field] !== "string") throw new Error(`missing "${field}"`);
      }
      if (!Array.isArray(data.prereqs)) throw new Error('missing "prereqs"');
      if (!STATUSES.has(data.status)) throw new Error(`unknown status "${data.status}"`);
      if (data.level !== level[1]) throw new Error(`level "${data.level}" differs from folder ${levelDir}`);
      const video = data.video;
      if (typeof video !== "object" || !video || Object.keys(video).some((key) => key !== "youtube" && key !== "tiktok")) {
        throw new Error('"video" must hold only "youtube" and "tiktok"');
      }
      if (data.status === "draft") return null;

      return {
        group, track, level: level[1] as Level, number: name[1]!, slug: name[2]!,
        title: data.title, status: data.status, prereqs: data.prereqs.map(String),
        body: content.trim(), ...readQuiz(path.join(dir, "quiz.md")), files: readCode(path.join(dir, "code")),
        scenes: readScenes(path.join(this.repoRoot, "web", "content", "scenes", group, track, `${folder}.json`)),
        youtubeId: youtubeId(video.youtube ?? null), tiktokUrl: tiktokUrl(video.tiktok ?? null),
      };
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      throw new Error(message.includes(dir) ? message : `${file}: ${message}`);
    }
  }
}

function readScenes(file: string): Scene[] {
  if (!existsSync(file)) return [];
  try {
    const scenes = JSON.parse(readFileSync(file, "utf8")) as Scene[];
    for (const { kind, title, items } of scenes) {
      const known = ["flow", "stack", "boxes"].includes(kind) && typeof title === "string";
      if (!known || !items.every((i) => typeof i.t === "string" && typeof i.step === "number")) {
        throw new Error("unexpected scene shape");
      }
    }
    return scenes;
  } catch (error) {
    throw new Error(`${file}: ${(error as Error).message}`);
  }
}

function directories(dir: string): string[] {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => e.name).sort();
}

function readQuiz(file: string): { quizIntro: string; quiz: QuizItem[] } {
  if (!existsSync(file)) return { quizIntro: "", quiz: [] };
  const text = readFileSync(file, "utf8");
  const match = /^([\s\S]*?)<details>\s*<summary>[^<]*<\/summary>([\s\S]*?)<\/details>/.exec(text);
  if (!match) throw new Error(`${file}: no answer block`);

  const questions = numberedItems(match[1]!.replace(/^# .*$/m, ""));
  const answers = numberedItems(match[2]!);
  const numbers = (items: [number, string][]) => items.map(([n]) => n).join(",");
  const leftover = answers.intro || text.slice(match[0].length).trim();
  if (leftover || !questions.items.length || numbers(questions.items) !== numbers(answers.items)) {
    throw new Error(`${file}: questions and answers do not pair up`);
  }
  return {
    quizIntro: questions.intro,
    quiz: questions.items.map(([, question], i) => ({ question, answer: answers.items[i]![1] })),
  };
}

function numberedItems(markdown: string): { intro: string; items: [number, string][] } {
  const intro: string[] = [];
  const items: { number: number; lines: string[] }[] = [];
  let fence = "";
  for (const line of markdown.split("\n")) {
    const start = fence ? null : /^(\d+)\.(?:\s+(.*))?$/.exec(line);
    if (start) items.push({ number: Number(start[1]), lines: [start[2] ?? ""] });
    else if (items.length) items.at(-1)!.lines.push(line.replace(new RegExp(`^ {0,${String(items.at(-1)!.number).length + 2}}`), ""));
    else intro.push(line);

    const marker = /^\s*(```|~~~)/.exec(start ? (start[2] ?? "") : line)?.[1];
    if (marker) fence = fence === marker ? "" : fence || marker;
  }
  return { intro: intro.join("\n").trim(), items: items.map((i) => [i.number, i.lines.join("\n").trim()]) };
}

function readCode(dir: string, prefix = ""): CodeFile[] {
  if (!existsSync(dir)) return [];
  const files: CodeFile[] = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith(".") && !KEPT_DOT_ENTRIES.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    const relative = prefix + entry.name;
    if (entry.isDirectory()) {
      if (!SKIPPED_DIRS.has(entry.name)) files.push(...readCode(full, `${relative}/`));
      continue;
    }
    if (!entry.isFile() || /\.(expected|class|pyc)$|(^|_)expected\.txt$/.test(entry.name) || statSync(full).size > MAX_CODE_BYTES) continue;
    const bytes = readFileSync(full);
    if (bytes.includes(0)) continue;
    const content = bytes.toString("utf8");
    files.push({
      path: relative,
      language: LANGUAGES[path.extname(entry.name).slice(1)] ?? "text",
      content,
      isSolution: SOLUTION.test(relative) || SOLUTION_HEADER.test(content.split("\n", 3).join("\n")),
    });
  }
  return files.sort((a, b) => a.path.localeCompare(b.path));
}
