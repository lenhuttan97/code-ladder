import type { Element, ElementContent, Root } from "hast";
import { toJsxRuntime } from "hast-util-to-jsx-runtime";
import type { ReactNode } from "react";
import { Fragment, jsx, jsxs } from "react/jsx-runtime";
import remarkGfm from "remark-gfm";
import remarkParse from "remark-parse";
import remarkRehype from "remark-rehype";
import { createHighlighter, type Highlighter } from "shiki";
import { unified } from "unified";
import { CodeBlock } from "../../../components/CodeBlock";
import { Mermaid } from "../../../components/Mermaid";
import type { Heading, MarkdownRenderer, Slot } from "../markdownRenderer";

const THEME = "dark-plus";
const LANGUAGES = [
  "python", "java", "javascript", "typescript", "jsx", "tsx", "sql", "bash", "console", "html", "css",
  "json", "yaml", "toml", "xml", "markdown", "properties", "diff", "c",
];
const ALIASES: Record<string, string> = { js: "javascript", ts: "typescript", sh: "bash", yml: "yaml" };

export class UnifiedMarkdownRenderer implements MarkdownRenderer {
  private highlighter?: Promise<Highlighter>;
  private readonly parser = unified().use(remarkParse).use(remarkGfm).use(remarkRehype);

  async render(markdown: string, slots: Slot[] = []): Promise<{ content: ReactNode; headings: Heading[] }> {
    const highlighter = await this.load();
    const tree = (await this.parser.run(this.parser.parse(markdown))) as Root;
    const headings = placeHeadings(tree);
    placeSlots(tree, slots);
    const content = toJsxRuntime(tree, {
      Fragment, jsx, jsxs,
      components: {
        "lesson-slot": ({ node }: { node?: Element }) => <>{slots[Number(node!.properties.dataSlot)]!.node}</>,
        pre: ({ node }) => {
          const { code, language } = fence(node!);
          if (language === "mermaid") return <Mermaid code={code} />;
          return this.block(highlighter, code, language);
        },
        table: ({ node: _, ...props }) => <div className="table-scroll"><table {...props} /></div>,
      },
      passNode: true,
    });
    return { content, headings };
  }

  async highlight(code: string, language: string, label?: string): Promise<ReactNode> {
    return this.block(await this.load(), code, language, label);
  }

  private block(highlighter: Highlighter, code: string, language: string, label?: string) {
    const name = ALIASES[language] ?? language;
    const lang = LANGUAGES.includes(name) ? name : "text";
    const html = highlighter.codeToHtml(code, { lang, theme: THEME });
    return <CodeBlock code={code} html={html} label={label ?? language} />;
  }

  private load(): Promise<Highlighter> {
    return (this.highlighter ??= createHighlighter({ themes: [THEME], langs: LANGUAGES }));
  }
}

function fence(pre: Element): { code: string; language: string } {
  const child = pre.children.find((c): c is Element => c.type === "element")!;
  const classes = (child.properties.className as string[] | undefined) ?? [];
  const language = classes.find((c) => c.startsWith("language-"))?.slice("language-".length) ?? "";
  return { code: textOf(child).replace(/\n$/, ""), language };
}

// Lesson sections start at "#"; the page title is the only h1, so every heading moves down one.
function placeHeadings(tree: Root): Heading[] {
  const headings: Heading[] = [];
  const seen = new Map<string, number>();
  for (const node of tree.children) {
    if (node.type !== "element") continue;
    const depth = /^h([1-6])$/.exec(node.tagName);
    if (!depth) continue;
    const level = Number(depth[1]);
    node.tagName = `h${Math.min(level + 1, 6)}`;
    if (level > 2) continue;

    const text = textOf(node).trim();
    const base = text.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\s-]/gu, "").trim().replace(/\s+/g, "-") || "muc";
    const count = (seen.get(base) ?? 0) + 1;
    seen.set(base, count);
    const id = count > 1 ? `${base}-${count}` : base;
    node.properties.id = id;
    headings.push({ id, text, sub: level === 2 });
  }
  return headings;
}

function placeSlots(tree: Root, slots: Slot[]): void {
  const holder = (i: number): Element => ({ type: "element", tagName: "lesson-slot", properties: { dataSlot: i }, children: [] });
  const headings = tree.children.flatMap((node, at) =>
    node.type === "element" && /^h[1-6]$/.test(node.tagName) ? [{ at, text: textOf(node).trim() }] : [],
  );
  const inserts = slots.map((slot, i) => {
    const match = headings.filter((h) => h.text === slot.heading)[slot.n - 1];
    const next = match && headings.find((h) => h.at > match.at);
    return { i, at: next ? next.at : tree.children.length };
  });
  // From the back, so earlier positions stay valid and same-section slots keep their order.
  for (const { i, at } of inserts.sort((a, b) => b.at - a.at || b.i - a.i)) tree.children.splice(at, 0, holder(i));
}

function textOf(node: Element | ElementContent): string {
  if (node.type === "text") return node.value;
  return node.type === "element" ? node.children.map(textOf).join("") : "";
}
