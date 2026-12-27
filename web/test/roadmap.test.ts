import { readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { MarkdownRoadmapParser } from "../src/content/services/impl/MarkdownRoadmapParser";

const parser = new MarkdownRoadmapParser();
const md = `# Roadmap: queue/core

- Nguồn chính:
  - https://example.com/source

## L0 — Beginner
Mục tiêu bậc: giải thích được hàng đợi giải quyết vấn đề gì.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 001 | \`why-queue\` — Vì sao cần hàng đợi | Tách việc chậm khỏi request | database/core#015 | https://example.com/a |
| 002 | \`useState\` — State với useState | a \\| b | 001 | https://example.com/b |

## Đối chiếu từ bản cũ

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 009 | \`old\` — Bài cũ | cũ | — | https://example.com/c |

## L4 — Master (tùy chọn)
Mục tiêu bậc: dạy lại được.
`;

describe("MarkdownRoadmapParser", () => {
  const roadmap = parser.parse("queue", "core", md);

  it("reads level heading, goal and rows", () => {
    expect(roadmap.levels[0]).toMatchObject({
      level: "L0", name: "Beginner", goal: "giải thích được hàng đợi giải quyết vấn đề gì.",
    });
    expect(roadmap.levels[0]!.rows[0]).toEqual({
      number: "001", slug: "why-queue", title: "Vì sao cần hàng đợi",
      goal: "Tách việc chậm khỏi request", level: "L0",
    });
  });

  it("keeps escaped pipes and capital slugs", () => {
    expect(roadmap.levels[0]!.rows[1]).toMatchObject({ slug: "useState", goal: "a | b" });
  });

  it("drops the source column and everything outside level tables", () => {
    const json = JSON.stringify(roadmap);
    expect(json).not.toContain("http");
    expect(json).not.toContain("Bài cũ");
  });

  it("accepts level headings with a suffix", () => {
    expect(roadmap.levels[1]).toMatchObject({ level: "L4", name: "Master", rows: [] });
  });

  it("parses every roadmap in the repository", () => {
    const root = path.resolve(import.meta.dirname, "../../roadmap");
    const files = readdirSync(root, { recursive: true, encoding: "utf8" }).filter((f) => f.endsWith(".md"));
    expect(files.length).toBeGreaterThan(20);
    for (const file of files) {
      const [group, name] = file.split(path.sep) as [string, string];
      const parsed = parser.parse(group, name.replace(".md", ""), readFileSync(path.join(root, file), "utf8"));
      expect(parsed.levels.some((l) => l.rows.length > 0), file).toBe(true);
    }
  });
});
