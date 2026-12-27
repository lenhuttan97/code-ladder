import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import { CodeFiles } from "../src/components/CodeFiles";
import { LessonNav } from "../src/components/LessonNav";
import { Quiz } from "../src/components/Quiz";
import { YouTubeEmbed } from "../src/components/YouTubeEmbed";
import { fileToOpen } from "../src/lib/codeFiles";

const file = (path: string, isSolution = false) => ({ path, isSolution, node: <pre>{path}</pre> });

describe("lesson parts", () => {
  it("keeps solution files inside a closed block", () => {
    const html = renderToStaticMarkup(<CodeFiles files={[file("demo.py"), file("you_do.py", true)]} open="demo.py" />);
    expect(html).toMatch(/<details class="solutions"><summary>Lời giải<\/summary>.*you_do\.py/);
    expect(html).not.toMatch(/<details[^>]*solutions[^>]*open/);
  });

  it("opens the first non-solution file named in the lesson, else the first one", () => {
    const files = [file("a.py"), file("b.py"), file("you_do.py", true)];
    expect(fileToOpen(files, "chạy `b.py` và you_do.py")).toBe("b.py");
    expect(fileToOpen(files, "không nhắc file")).toBe("a.py");
    expect(fileToOpen([file("you_do.py", true)], "")).toBeUndefined();
  });

  it("renders each quiz answer closed", () => {
    const html = renderToStaticMarkup(<Quiz intro={null} items={[{ question: "H?", answer: "Đ" }, { question: "I?", answer: "K" }]} />);
    expect(html.match(/<details>/g)).toHaveLength(2);
    expect(html).toContain("Xem đáp án");
  });

  it("does not call YouTube before the reader clicks", () => {
    const html = renderToStaticMarkup(<YouTubeEmbed id="abc123DEF45" />);
    expect(html).toContain("<button");
    expect(html).not.toContain("<iframe");
    expect(html).not.toContain("youtube");
  });

  it("renders nothing for a lesson without code or neighbours", () => {
    expect(renderToStaticMarkup(<CodeFiles files={[]} />)).toBe("");
    expect(renderToStaticMarkup(<LessonNav prev={null} next={null} />)).toBe("");
  });
});
