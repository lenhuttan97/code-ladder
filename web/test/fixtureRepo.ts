import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";

export function fixtureRepo(files: Record<string, string | Buffer>): string {
  const root = mkdtempSync(path.join(tmpdir(), "web-fixture-"));
  for (const [file, content] of Object.entries(files)) {
    const target = path.join(root, file);
    mkdirSync(path.dirname(target), { recursive: true });
    writeFileSync(target, content);
  }
  return root;
}

export function lessonMd(overrides: Record<string, string> = {}, body = "# Mục tiêu\n\nNội dung.\n"): string {
  const fields: Record<string, string> = {
    title: '"Bài thử"', track: "java", level: "L0", prereqs: "[]", status: "verified",
    sources: "\n  - https://example.com/secret-source", video: "\n  youtube: null\n  tiktok: null", ...overrides,
  };
  const frontmatter = Object.entries(fields).filter(([, v]) => v !== "").map(([k, v]) => `${k}: ${v}`);
  return `---\n${frontmatter.join("\n")}\n---\n\n${body}`;
}

export const quizMd = `# Quiz: Bài thử

Trả lời mà không mở lại bài.

1. Đoán output.
   \`\`\`python
   print(1)
   \`\`\`
2. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. \`1\`
2. Vì thế.

</details>
`;
