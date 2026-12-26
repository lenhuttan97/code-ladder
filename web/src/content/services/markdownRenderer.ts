import type { ReactNode } from "react";

export interface Heading { id: string; text: string; sub: boolean }

export interface MarkdownRenderer {
  render(markdown: string): Promise<{ content: ReactNode; headings: Heading[] }>;
  highlight(code: string, language: string, label?: string): Promise<ReactNode>;
}
