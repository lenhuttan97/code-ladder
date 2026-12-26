import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import { SceneStepper } from "../src/components/SceneStepper";
import type { Scene } from "../src/content/types";

const scene: Scene = {
  kind: "flow", title: "Ba bước", loop: true,
  items: [{ t: "Mở", step: 0 }, { t: "Tìm", s: "mục dữ liệu", step: 1 }, { t: "Tắt", step: 2 }],
};

it("shows every item in the static page, with step controls and nothing dimmed", () => {
  const html = renderToStaticMarkup(<SceneStepper scene={scene} />);
  for (const text of ["Ba bước", "Mở", "Tìm", "mục dữ liệu", "Tắt", "Trước", "Tiếp", "bước 1/2", "lặp lại"]) {
    expect(html).toContain(text);
  }
  expect(html).not.toContain("is-waiting");
});

it("colors items by their own code, else by position", () => {
  const items = [{ t: "A", step: 0, c: "warn" }, { t: "B", step: 0 }];
  const html = renderToStaticMarkup(<SceneStepper scene={{ kind: "flow", title: "T", items }} />);
  expect(html).toContain('class="c-warn"');
  expect(html).toContain('class="c-2"');
});

it("has no controls when nothing appears step by step", () => {
  const html = renderToStaticMarkup(<SceneStepper scene={{ kind: "stack", title: "T", items: [{ t: "A", step: 0 }] }} />);
  expect(html).not.toContain("<button");
  expect(html).toContain("scene-stack");
});
