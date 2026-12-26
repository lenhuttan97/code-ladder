import { describe, expect, it } from "vitest";
import { findLesson, lessonUrls, missingLinks } from "../scripts/links.mjs";
import { fixtureRepo, lessonMd } from "./fixtureRepo";

const urls = ["/java/core/001-jdk-setup", "/java/core/002-hello"];

describe("published links", () => {
  it("reports a published link that no longer exists", () => {
    expect(missingLinks(["/java/core/009-old"], urls, [])).toEqual(["/java/core/009-old"]);
  });

  it("accepts it when vercel.json redirects it", () => {
    expect(missingLinks(["/java/core/009-old"], urls, ["/java/core/009-old"])).toEqual([]);
  });

  it("does not fail on new unpublished lessons", () => {
    expect(missingLinks([urls[0]!], urls, [])).toEqual([]);
  });

  it("lists non-draft lessons and finds one by track and number", () => {
    const root = fixtureRepo({
      "tracks/java/core/L0-beginner/001-jdk-setup/lesson.md": lessonMd(),
      "tracks/java/core/L0-beginner/002-hello/lesson.md": lessonMd({ status: "draft" }),
    });
    expect(lessonUrls(root)).toEqual(["/java/core/001-jdk-setup"]);
    expect(findLesson(lessonUrls(root), "java/core/001")).toBe("/java/core/001-jdk-setup");
    expect(() => findLesson(lessonUrls(root), "java/core/002")).toThrow();
  });
});
