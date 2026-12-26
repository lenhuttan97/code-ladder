import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { Ladder } from "../src/components/Ladder";
import type { Lesson, TrackLevel } from "../src/content/types";

const lesson = { url: "/queue/core/001-why", number: "001", title: "Vì sao", level: "L1" } as Lesson;
const levels: TrackLevel[] = [
  { level: "L1", name: "Junior", goal: "xây được job nền.", lessons: [lesson] },
  { level: "L2", name: "Mid", goal: "thiết kế luồng.", lessons: [] },
];

describe("Ladder", () => {
  it("lists lessons under their level and marks an empty level", () => {
    const html = renderToStaticMarkup(<Ladder levels={levels} />);
    expect(html).toContain('href="/queue/core/001-why"');
    expect(html).toContain("Junior");
    expect(html).toContain("chưa có bài");
  });

  it("marks the current lesson and drops goals when compact", () => {
    const html = renderToStaticMarkup(<Ladder levels={levels} currentUrl={lesson.url} compact />);
    expect(html).toContain('aria-current="page"');
    expect(html).not.toContain("xây được job nền");
  });
});
