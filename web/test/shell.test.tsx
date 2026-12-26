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

it("keeps an icon rail for the collapsed sidebar", () => {
  const home = renderToStaticMarkup(<Sidebar tracks={[track]} />);
  expect(home).toContain('class="rail"');
  expect(home).toContain('src="/icons/java.svg"');
  expect(home).toContain('title="Java"');

  const inside = renderToStaticMarkup(<Sidebar tracks={[track]} current={track} />);
  expect(inside).toContain('href="/java/core#L0"');
  expect(inside).toContain('title="L0 Beginner"');
});

it("labels every rail item and heads the column with the collapse button", () => {
  const home = renderToStaticMarkup(<Sidebar tracks={[track]} />);
  expect(home).toContain('<span class="rail-label">Java</span>');
  expect(home).toMatch(/class="sidebar-top"><p[^>]*>Lộ trình<\/p><button/);

  const inside = renderToStaticMarkup(<Sidebar tracks={[track]} current={track} />);
  expect(inside).toContain('<span class="rail-label">Beginner</span>');
  expect(inside).toContain('<span class="rail-label">Trang chủ</span>');
});
