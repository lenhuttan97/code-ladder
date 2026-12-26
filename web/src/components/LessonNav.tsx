import Link from "next/link";
import type { LessonRef } from "../content/types";
import { inlineCode } from "../lib/inline";
import { vi } from "../messages/vi";

export function LessonNav({ prev, next }: { prev: LessonRef | null; next: LessonRef | null }) {
  if (!prev && !next) return null;
  const link = (lesson: LessonRef, label: string, className: string) => (
    <Link href={lesson.url} className={className}>
      <span>{label}</span>
      {inlineCode(lesson.title)}
    </Link>
  );
  return (
    <nav className="lesson-nav" aria-label={vi.lessonNav}>
      {prev && link(prev, vi.previous, "prev")}
      {next && link(next, vi.next, "next")}
    </nav>
  );
}
