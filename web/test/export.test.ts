import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";
import { lessonUrls } from "../scripts/links.mjs";

const out = path.resolve(import.meta.dirname, "../out");

// Run after `npm run build`, with `npm run test:export`.
describe.skipIf(!process.env.CHECK_EXPORT)("exported site", () => {
  const urls = process.env.CHECK_EXPORT ? lessonUrls(path.resolve(import.meta.dirname, "../..")) : [];

  it("has one page per non-draft lesson", () => {
    expect(urls.length).toBeGreaterThan(400);
    expect(urls.filter((url) => !existsSync(`${out}${url}.html`))).toEqual([]);
  });

  it("never mentions the GitHub account", () => {
    const leaks = readdirSync(out, { recursive: true, encoding: "utf8" })
      .filter((file) => /\.(html|js|txt|css|json)$/.test(file))
      .filter((file) => /lenhuttan97/i.test(readFileSync(path.join(out, file), "utf8")));
    expect(leaks).toEqual([]);
  });

  it("shows the CC licence on the AI Fluency lesson", () => {
    const url = urls.find((u) => u.startsWith("/llm/core/005-"))!;
    expect(readFileSync(`${out}${url}.html`, "utf8")).toContain("CC BY-NC-SA");
  });
});
