import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import { Sidebar } from "../src/components/Sidebar";
import { ThemeSwitch } from "../src/components/ThemeSwitch";
import type { Track } from "../src/content/types";

const track: Track = {
  group: "java", track: "core", url: "/java/core",
  levels: [{ level: "L0", name: "Beginner", goal: "", lessons: [] }],
};

it("offers the three themes as radio buttons", () => {
  const html = renderToStaticMarkup(<ThemeSwitch />);
  expect(html.match(/type="radio"/g)).toHaveLength(3);
});

it("makes every sidebar section foldable and the sidebar itself collapsible", () => {
  for (const sidebar of [<Sidebar tracks={[track]} />, <Sidebar tracks={[track]} current={track} />]) {
    const html = renderToStaticMarkup(sidebar);
    expect(html).toContain("<details open");
    expect(html).toContain("<summary");
    expect(html).toContain("sidebar-collapse");
  }
});
