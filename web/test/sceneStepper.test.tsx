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

it("keeps an answer closed until asked, without its title", () => {
  const html = renderToStaticMarkup(<SceneStepper scene={{ ...scene, answer: true }} />);
  expect(html).toMatch(/^<details class="scene-answer"><summary>Xem đáp án<\/summary>/);
  expect(html).not.toContain("open");
});

it("shows each name tag once, on its final block, and the footnote", () => {
  const html = renderToStaticMarkup(<SceneStepper scene={{
    kind: "boxes", title: "T", note: "số minh hoạ", items: [{ t: "X", step: 0 }, { t: "Y", step: 0 }],
    tags: [{ t: "tên", on: 0, step: 1 }, { t: "tên", on: 1, step: 2 }],
  }} />);
  expect(html.match(/class="scene-tag"/g)).toHaveLength(1);
  expect(html).toMatch(/Y<\/span>.*|class="scene-tag">tên/);
  expect(html).toContain("số minh hoạ");
  expect(html).toContain("bước 1/2");
});

it("has no controls for a single step, and keeps focusable buttons at the ends", () => {
  const one = renderToStaticMarkup(<SceneStepper scene={{ kind: "flow", title: "T", items: [{ t: "A", step: 1 }] }} />);
  expect(one).not.toContain("<button");
  const many = renderToStaticMarkup(<SceneStepper scene={scene} />);
  expect(many).toContain('aria-disabled="true"');
  expect(many).not.toMatch(/ disabled=""/);
});

it("has no controls when nothing appears step by step", () => {
  const html = renderToStaticMarkup(<SceneStepper scene={{ kind: "stack", title: "T", items: [{ t: "A", step: 0 }] }} />);
  expect(html).not.toContain("<button");
  expect(html).toContain("scene-stack");
});
