import type { ReactNode } from "react";

// Roadmap titles and goals use only backtick code, so a full markdown pass is not needed.
export function inlineCode(text: string): ReactNode[] {
  return text.split(/`([^`]+)`/).map((part, i) => (i % 2 ? <code key={i}>{part}</code> : part));
}
