import type { ReactNode } from "react";

export interface Heading { id: string; text: string; sub: boolean }

// Extra content placed at the end of the section under the n-th heading with this text.
export interface Slot { heading: string; n: number; node: ReactNode }

export interface MarkdownRenderer {
  render(markdown: string, slots?: Slot[]): Promise<{ content: ReactNode; headings: Heading[] }>;
  highlight(code: string, language: string, label?: string): Promise<ReactNode>;
}
