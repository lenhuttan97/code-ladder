import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { Sidebar } from "../src/components/Sidebar";
import type { Lesson, Track } from "../src/content/types";

const track = (group: string, slug: string): Track => ({
  group, track: "core", url: `/${group}/core`,
  levels: [{ level: "L0", name: "Beginner", goal: "", lessons: [{ url: `/${group}/core/${slug}`, number: "000", title: slug } as Lesson] }],
});
const [java, python] = [track("java", "000-jvm"), track("python", "000-py")];

describe("Sidebar", () => {
  it("lists tracks by group outside a track", () => {
    const html = renderToStaticMarkup(<Sidebar tracks={[java, python]} />);
    expect(html).toContain('href="/java/core"');
    expect(html).toContain('href="/python/core"');
    expect(html).not.toContain("000-py");
    expect(html).toContain('popoverTarget="sidebar"');
  });

  it("lists the lessons of the current track with a way back", () => {
    const html = renderToStaticMarkup(<Sidebar tracks={[java, python]} current={python} currentUrl="/python/core/000-py" />);
    expect(html).toContain('href="/"');
    expect(html).toContain('aria-current="page"');
    expect(html).not.toContain('href="/java/core"');
  });
});
