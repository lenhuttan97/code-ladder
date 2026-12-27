import { describe, expect, it } from "vitest";
import { lessonUrl, visibleLevels } from "../src/lib/levels";

const levels = (...counts: number[]) => counts.map((n, i) => ({ level: `L${i}`, lessons: Array(n).fill(0) }));

describe("levels", () => {
  it("keeps an empty level only between two written levels", () => {
    expect(visibleLevels(levels(0, 2, 0, 1, 0)).map((l) => l.level)).toEqual(["L1", "L2", "L3"]);
  });

  it("hides everything when nothing is written", () => {
    expect(visibleLevels(levels(0, 0))).toEqual([]);
  });

  it("builds the lesson URL", () => {
    expect(lessonUrl("java", "core", "001", "jdk-setup")).toBe("/java/core/001-jdk-setup");
  });
});
