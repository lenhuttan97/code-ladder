import { describe, expect, it } from "vitest";
import { parseScenes } from "../scripts/scenes.mjs";

const scene = (type: string, slots: string) =>
  `## Scene 1 — x\n\n- type: ${type}\n- voiceover: "lời đọc bí mật"\n- slots: ${slots}\n\n`;

const flow = scene("board", JSON.stringify({
  "board.layout": "flow", "board.title": "Ba bước", "board.loop": true,
  "board.items": [{ t: "A" }, { t: "B", s: "phụ", at: "hai" }, { t: "C", at: "hai" }, { t: "D", at: "bốn", icon: "gear", c: 1 }],
}));
const boxes = scene("scene-3d", JSON.stringify({
  "scene-3d.model": "boxes", "scene-3d.title": "Hộp", "scene-3d.items": [{ t: "trời", at: "trời" }],
}));
const rows = scene("board", JSON.stringify({ "board.layout": "rows", "board.items": [{ t: "bỏ" }] }));

describe("parseScenes", () => {
  it("keeps flow boards and 3D scenes and numbers the steps", () => {
    expect(parseScenes(`# Storyboard\n\n${flow}${rows}${boxes}`)).toEqual([
      { kind: "flow", title: "Ba bước", loop: true, items: [
        { t: "A", step: 0 }, { t: "B", s: "phụ", step: 1 }, { t: "C", step: 1 }, { t: "D", step: 2, c: "1" },
      ] },
      { kind: "boxes", title: "Hộp", items: [{ t: "trời", step: 1 }] },
    ]);
  });

  it("never carries the narration", () => {
    expect(JSON.stringify(parseScenes(flow))).not.toContain("bí mật");
  });

  const lessonBody = [
    "# Mục tiêu", "Nói được về bánh mì và xe đạp.",
    "# Giải thích", "## Bánh mì", "Nhào bột rồi nướng bánh trong lò.", "```bash\n# không phải tiêu đề\n```",
    "## Xe đạp", "Đạp bàn đạp, xích quay bánh sau.",
    "## Bánh mì", "Ăn bánh với bơ và mứt.",
  ].join("\n\n");
  const about = (title: string, narration: string) => flow.replace("Ba bước", title).replace("lời đọc bí mật", narration);

  it("places each scene under the lesson section it talks about, in video order", () => {
    const storyboard = about("Nướng", "nhào bột rồi nướng bánh trong lò") + about("Đạp", "bàn đạp làm xích quay bánh sau")
      + about("Ăn", "ăn bánh với bơ và mứt");
    expect(parseScenes(storyboard, lessonBody).map((s) => s.section)).toEqual([
      { heading: "Bánh mì", n: 1 }, { heading: "Xe đạp", n: 1 }, { heading: "Bánh mì", n: 2 },
    ]);
  });

  it("lets a hand-picked section win when the video runs in another order", () => {
    const storyboard = about("Đạp", "bàn đạp làm xích quay bánh sau") + about("Nướng", "nhào bột rồi nướng bánh trong lò");
    expect(parseScenes(storyboard, lessonBody, { "Nướng": "Bánh mì" })[1]!.section).toEqual({ heading: "Bánh mì", n: 1 });
  });

  it("stops when a hand-picked scene or section no longer exists", () => {
    expect(() => parseScenes(about("Đạp", "x"), lessonBody, { "Không có": "Bánh mì" })).toThrow(/Không có/);
    expect(() => parseScenes(about("Đạp", "x"), lessonBody, { "Đạp": "Mục lạ" })).toThrow(/Mục lạ/);
  });

  it("keeps the colors of the items", () => {
    expect(parseScenes(flow)[0]!.items[3]).toMatchObject({ c: "1" });
  });

  it("marks answer scenes by label, title, or the pause before them", () => {
    const labelled = boxes.replace('"scene-3d.model"', '"scene-3d.kicker":"ĐÁP ÁN","scene-3d.model"');
    const titled = flow.replace("Ba bước", "Đáp án câu 1");
    const question = "## Scene 1 — hỏi\n\n- type: title\n- hold: 1s clock\n\n";
    expect(parseScenes(labelled + titled + question + flow + boxes).map((s) => s.answer ?? false))
      .toEqual([true, true, true, false]);
  });

  it("keeps name tags, their moves, and the footnote", () => {
    const tagged = scene("scene-3d", JSON.stringify({
      "scene-3d.model": "boxes", "scene-3d.title": "Tên", "scene-3d.note": "số minh hoạ",
      "scene-3d.items": [{ t: "1" }, { t: "2", at: "hai" }],
      "scene-3d.tags": [{ t: "a", on: 0, at: "hai" }, { t: "a", on: 1, at: "ba" }],
    }));
    expect(parseScenes(tagged)[0]).toMatchObject({
      note: "số minh hoạ",
      items: [{ t: "1", step: 0 }, { t: "2", step: 1 }],
      tags: [{ t: "a", on: 0, step: 1 }, { t: "a", on: 1, step: 2 }],
    });
  });

  it("stops on broken slots", () => {
    expect(() => parseScenes(scene("scene-3d", "{broken"))).toThrow(/Scene 1/);
  });
});
