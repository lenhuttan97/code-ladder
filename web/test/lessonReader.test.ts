import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { FsLessonReader } from "../src/content/services/impl/FsLessonReader";
import { fixtureRepo, lessonMd, quizMd } from "./fixtureRepo";

const dir = "tracks/java/core/L0-beginner/001-demo";
const read = (files: Record<string, string | Buffer>) => new FsLessonReader(fixtureRepo(files)).readAll();
const lesson = { [`${dir}/lesson.md`]: lessonMd(), [`${dir}/quiz.md`]: quizMd };

describe("FsLessonReader", () => {
  it("takes track, number and slug from the path, not from frontmatter", () => {
    expect(read(lesson)[0]).toMatchObject({
      group: "java", track: "core", level: "L0", number: "001", slug: "demo", title: "Bài thử",
    });
  });

  it("never carries the sources field", () => {
    expect(JSON.stringify(read(lesson))).not.toContain("secret-source");
  });

  it("skips drafts and folders without lesson.md", () => {
    const lessons = read({
      ...lesson,
      "tracks/java/core/L0-beginner/002-draft/lesson.md": lessonMd({ status: "draft" }),
      "tracks/java/core/L0-beginner/003-only-code/code/Main.java": "class Main {}",
    });
    expect(lessons.map((l) => l.slug)).toEqual(["demo"]);
  });

  it("pairs quiz questions with answers by number", () => {
    const { quiz, quizIntro } = read(lesson)[0]!;
    expect(quizIntro).toBe("Trả lời mà không mở lại bài.");
    expect(quiz).toEqual([
      { question: "Đoán output.\n```python\nprint(1)\n```", answer: "`1`" },
      { question: "Vì sao?", answer: "Vì thế." },
    ]);
  });

  it("reads an answer whose number stands alone on its line", () => {
    const quiz = quizMd.replace("2. Vì thế.", "2.\n   ```\n   ok\n   ```");
    expect(read({ ...lesson, [`${dir}/quiz.md`]: quiz })[0]!.quiz[1]!.answer).toBe("```\nok\n```");
  });

  it("throws with the file path when quiz numbers do not match", () => {
    expect(() => read({ ...lesson, [`${dir}/quiz.md`]: quizMd.replace("2. Vì thế.", "3. Vì thế.") }))
      .toThrow(/001-demo\/quiz\.md/);
  });

  it.each(["title", "level", "status", "prereqs"])("throws with the file path when %s is missing", (field) => {
    expect(() => read({ ...lesson, [`${dir}/lesson.md`]: lessonMd({ [field]: "" }) }))
      .toThrow(/001-demo\/lesson\.md/);
  });

  it("filters code files", () => {
    const code = `${dir}/code`;
    const files = read({
      ...lesson,
      [`${code}/demo.py`]: "print(1)",
      [`${code}/run.sh`]: "python demo.py",
      [`${code}/youDo1.py`]: "# solution",
      [`${code}/demo.expected`]: "1",
      [`${code}/expected/demo.txt`]: "1",
      [`${code}/big.txt`]: "x".repeat(60 * 1024),
      [`${code}/image.bin`]: Buffer.from([1, 0, 2]),
      [`${code}/__pycache__/demo.pyc`]: "x",
      [`${code}/node_modules/a/index.js`]: "x",
      [`${code}/.env`]: "TOKEN=x",
      [`${code}/.gitkeep`]: "",
    })[0]!.files;
    expect(files.map((f) => f.path)).toEqual(["demo.py", "run.sh", "youDo1.py"]);
    expect(files.map((f) => f.language)).toEqual(["python", "bash", "python"]);
    expect(files.map((f) => f.isSolution)).toEqual([false, false, true]);
  });

  it("treats answer and solution files as solutions", () => {
    const code = `${dir}/code`;
    const files = read({
      ...lesson,
      [`${code}/answers.py`]: "1", [`${code}/test_answers.py`]: "1", [`${code}/solutions.sh`]: "1",
      [`${code}/demo.py`]: "1",
    })[0]!.files;
    expect(files.filter((f) => f.isSolution).map((f) => f.path)).toEqual(["answers.py", "solutions.sh", "test_answers.py"]);
  });

  it("hides expected output files but keeps the repository config a lesson teaches", () => {
    const code = `${dir}/code`;
    const files = read({
      ...lesson,
      [`${code}/expected.txt`]: "1", [`${code}/demo_expected.txt`]: "1",
      [`${code}/.github/workflows/ci.yml`]: "on: push", [`${code}/.githooks/pre-commit`]: "exit 0",
      [`${code}/.gitignore`]: "dist", [`${code}/.env`]: "TOKEN=x", [`${code}/.venv/pyvenv.cfg`]: "x",
    })[0]!.files;
    expect(files.map((f) => f.path).sort()).toEqual([".githooks/pre-commit", ".github/workflows/ci.yml", ".gitignore"]);
  });

  it("treats a file whose header says it holds solutions as a solution", () => {
    const code = `${dir}/code`;
    const files = read({
      ...lesson,
      [`${code}/exercises.py`]: '"""Solutions for the You Do exercises."""',
      [`${code}/word_tools.py`]: "# module: solutions for the exercises",
      [`${code}/demo.py`]: "a = 1\nb = 2\nc = 3\n# solutions for later",
    })[0]!.files;
    expect(files.filter((f) => f.isSolution).map((f) => f.path)).toEqual(["exercises.py", "word_tools.py"]);
  });

  it.each([
    ["an unknown status", { status: "Draft" }],
    ["a level that differs from its folder", { level: "L3" }],
    ["a missing video block", { video: "" }],
    ["a mistyped video key", { video: "\n  youtub: null" }],
    ["a video block that is a string", { video: "https://youtu.be/abc123DEF45" }],
  ])("stops on %s", (_, fields) => {
    expect(() => read({ ...lesson, [`${dir}/lesson.md`]: lessonMd(fields) })).toThrow(/001-demo\/lesson\.md/);
  });

  it.each([
    ["text after the answers", `${quizMd}\nThêm đáp án.\n`],
    ["text before the first answer", quizMd.replace("</summary>\n", "</summary>\n\nLưu ý.\n")],
  ])("stops on a quiz with %s", (_, quiz) => {
    expect(() => read({ ...lesson, [`${dir}/quiz.md`]: quiz })).toThrow(/quiz\.md/);
  });

  it("stops when there is no lesson at all", () => {
    expect(() => read({ "roadmap/java/core.md": "x" })).toThrow(/No lessons/);
  });

  it("attaches the exported scenes of a lesson, and none when there is no file", () => {
    const scene = { kind: "flow", title: "T", items: [{ t: "A", step: 0 }] };
    expect(read(lesson)[0]!.scenes).toEqual([]);
    const file = "web/content/scenes/java/core/001-demo.json";
    expect(read({ ...lesson, [file]: JSON.stringify([scene]) })[0]!.scenes).toEqual([scene]);
  });

  it.each(["{", JSON.stringify([{ kind: "pie", title: "T", items: [] }]), JSON.stringify([{ kind: "flow", title: "T" }])])(
    "stops on a broken scene file %s",
    (content) => {
      expect(() => read({ ...lesson, "web/content/scenes/java/core/001-demo.json": content })).toThrow(/001-demo\.json/);
    },
  );

  it("reads all lessons in the repository", () => {
    const root = path.resolve(import.meta.dirname, "../..");
    const published = readdirSync(path.join(root, "tracks"), { recursive: true, encoding: "utf8" })
      .filter((f) => f.split(path.sep).length === 5 && f.endsWith(`${path.sep}lesson.md`))
      .filter((f) => !/^status:\s*draft/m.test(readFileSync(path.join(root, "tracks", f), "utf8")));
    expect(new FsLessonReader(root).readAll()).toHaveLength(published.length);
  });
});
