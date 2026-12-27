import { renderToStaticMarkup } from "react-dom/server";
import { beforeAll, describe, expect, it } from "vitest";
import { UnifiedMarkdownRenderer } from "../src/content/services/impl/UnifiedMarkdownRenderer";

const renderer = new UnifiedMarkdownRenderer();
const html = async (markdown: string) => renderToStaticMarkup(<>{(await renderer.render(markdown)).content}</>);

describe("UnifiedMarkdownRenderer", () => {
  beforeAll(() => renderer.render("x"), 30_000);

  it("shows angle brackets in code and prose as text", async () => {
    const out = await html("Dùng `List<String>`.\n\n```jsx\nconst a = <Panel />;\n```");
    expect(out).toContain("List&lt;String&gt;");
    expect(out).not.toContain("<string>");
    expect(out).not.toContain("<panel");
  });

  it("does not emit raw HTML or script links from markdown", async () => {
    const out = await html('<script>alert(1)</script>\n\n<img src=x onerror=alert(1)>\n\n[x](javascript:alert(1))');
    expect(out).not.toContain("<script");
    expect(out).not.toContain("onerror");
    expect(out).not.toContain("javascript:alert");  // React swaps such links for an error stub
  });

  it("renders unknown and unlabeled fences as plain text with a copy button", async () => {
    const out = await html("```nope\nabc def\n```\n\n```\nghi\n```");
    expect(out).toContain("abc def");
    expect(out).toContain("ghi");
    expect(out.match(/Chép/g)).toHaveLength(2);
  });

  it("returns headings shifted under the page title, with unique Vietnamese ids", async () => {
    const { headings, content } = await renderer.render("# Mục tiêu\n\n## Ví dụ `print`\n\n## Ví dụ `print`\n\n### Sâu hơn");
    expect(headings).toEqual([
      { id: "mục-tiêu", text: "Mục tiêu", sub: false },
      { id: "ví-dụ-print", text: "Ví dụ print", sub: true },
      { id: "ví-dụ-print-2", text: "Ví dụ print", sub: true },
    ]);
    const out = renderToStaticMarkup(<>{content}</>);
    expect(out).toContain('<h2 id="mục-tiêu">');
    expect(out).not.toContain("<h1");
  });

  it("wraps tables so they scroll on their own", async () => {
    expect(await html("| a |\n|---|\n| 1 |")).toContain('<div class="table-scroll"><table>');
  });

  it("puts a slot at the end of its section, and at the end of the page when the heading is gone", async () => {
    const { content } = await renderer.render("## A\n\nmột\n\n## B\n\nhai", [
      { heading: "A", n: 1, node: <p>sau A</p> }, { heading: "mất", n: 1, node: <p>cuối trang</p> },
    ]);
    expect(renderToStaticMarkup(<>{content}</>).replace(/\n/g, "")).toMatch(/một<\/p><p>sau A<\/p><h3[^>]*>B<\/h3><p>hai<\/p><p>cuối trang<\/p>$/);
  });

  it("hands mermaid fences to the Mermaid component", async () => {
    expect(await html("```mermaid\ngraph TD; A-->B\n```")).toContain('class="mermaid-diagram"');
  });
});
