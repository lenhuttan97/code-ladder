import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import { Sidebar } from "../src/components/Sidebar";
import type { Lesson, Track } from "../src/content/types";

const track = (group: string, slug: string): Track => ({
  group, track: "core", url: `/${group}/core`,
  levels: [{ level: "L0", name: "Beginner", goal: "", lessons: [{ url: `/${group}/core/${slug}`, number: "000", title: slug } as Lesson] }],
});

it("lists every track and opens only the current one", () => {
  const [java, python] = [track("java", "000-jvm"), track("python", "000-py")];
  const html = renderToStaticMarkup(<Sidebar tracks={[java, python]} current={python} />);
  expect(html).toContain('href="/java/core"');
  expect(html).toContain('href="/python/core/000-py"');
  expect(html).not.toContain('href="/java/core/000-jvm"');
  expect(html).toContain('popoverTarget="sidebar"');
});
