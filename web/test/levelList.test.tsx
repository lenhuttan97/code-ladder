import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import { LevelList } from "../src/components/LevelList";
import type { Lesson, TrackLevel } from "../src/content/types";

const lesson = { url: "/queue/core/001-why", number: "001", title: "Vì sao", goal: "Tách việc chậm" } as Lesson;
const levels: TrackLevel[] = [
  { level: "L1", name: "Junior", goal: "xây được job nền.", lessons: [lesson] },
  { level: "L2", name: "Mid", goal: "thiết kế luồng.", lessons: [] },
];

it("shows each level as an anchored section and marks an empty one", () => {
  const html = renderToStaticMarkup(<LevelList levels={levels} />);
  expect(html).toContain('id="L1"');
  expect(html).toContain('href="/queue/core/001-why"');
  expect(html).toContain("Tách việc chậm");
  expect(html).toContain("chưa có bài");
});
