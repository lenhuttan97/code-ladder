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
        { t: "A", step: 0 }, { t: "B", s: "phụ", step: 1 }, { t: "C", step: 1 }, { t: "D", step: 2 },
      ] },
      { kind: "boxes", title: "Hộp", items: [{ t: "trời", step: 1 }] },
    ]);
  });

  it("never carries the narration", () => {
    expect(JSON.stringify(parseScenes(flow))).not.toContain("bí mật");
  });

  it("stops on broken slots", () => {
    expect(() => parseScenes(scene("scene-3d", "{broken"))).toThrow(/Scene 1/);
  });
});
