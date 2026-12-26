import { renderToStaticMarkup } from "react-dom/server";
import { expect, it } from "vitest";
import Home from "../src/app/page";

it("introduces the site with real figures, the tracks and how to study", () => {
  process.chdir(new URL("..", import.meta.url).pathname);
  const html = renderToStaticMarkup(<Home />);
  expect(html).toMatch(/\d{3} bài/);
  expect(html).toContain('id="lo-trinh"');
  expect(html).toContain('href="/java/core"');
  for (const text of ["Web này để làm gì", "Beginner", "Master", "Lỗi hay gặp", "Cách học gợi ý"]) expect(html).toContain(text);
});
