import { readFileSync } from "node:fs";
import path from "node:path";
import { describe, expect, it } from "vitest";

const css = readFileSync(path.resolve(import.meta.dirname, "../src/styles/tokens.css"), "utf8");

function block(selector: string): Record<string, string> {
  const start = css.indexOf(`${selector} {`);
  if (start < 0) throw new Error(`no block ${selector}`);
  const body = css.slice(start, css.indexOf("}", start));
  return Object.fromEntries([...body.matchAll(/(--[\w-]+):\s*([^;]+);/g)].map((m) => [m[1]!, m[2]!.trim()]));
}

function luminance(hex: string): number {
  const [r, g, b] = [1, 3, 5].map((i) => {
    const c = parseInt(hex.slice(i, i + 2), 16) / 255;
    return c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  }) as [number, number, number];
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}

const contrast = (a: string, b: string) => {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x) as [number, number];
  return (hi + 0.05) / (lo + 0.05);
};

it.each(["light", "dark"])("%s diagram colors stand out from the card", (theme) => {
  const tokens = block(theme === "light" ? ":root" : ':root[data-theme="dark"]');
  for (const name of ["--c-1", "--c-2", "--c-3", "--c-4", "--c-5", "--c-6"]) {
    expect(contrast(tokens[name]!, tokens["--surface"]!)).toBeGreaterThanOrEqual(3);
  }
});

describe.each([["light", ":root"], ["dark", ':root[data-theme="dark"]']])("%s tokens", (_, selector) => {
  const tokens = block(selector);

  it.each(["--text", "--muted", "--link", "--ok", "--warn", "--err"])("%s is readable on both backgrounds", (name) => {
    for (const background of ["--bg", "--surface"]) {
      expect(contrast(tokens[name]!, tokens[background]!)).toBeGreaterThanOrEqual(4.5);
    }
  });
});

it("uses the same dark values for the system setting as for the manual one", () => {
  expect(block(":root:not([data-theme])")).toEqual(block(':root[data-theme="dark"]'));
});
