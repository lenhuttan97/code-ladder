import Link from "next/link";
import type { TrackLevel } from "../content/types";
import { vi } from "../messages/vi";

export function Ladder({ levels, currentUrl, compact = false }: {
  levels: TrackLevel[]; currentUrl?: string; compact?: boolean;
}) {
  return (
    <ol className={compact ? "ladder ladder-compact" : "ladder"}>
      {levels.map(({ level, name, goal, lessons }) => (
        <li key={level} className={lessons.length ? "rung" : "rung rung-empty"}>
          <h2><span className="rung-level">{level}</span> {name}</h2>
          {!compact && goal && <p className="muted">{goal}</p>}
          {lessons.length === 0 ? <p className="muted">{vi.noLessons}</p> : (
            <ul>
              {lessons.map((lesson) => (
                <li key={lesson.url}>
                  <Link href={lesson.url} aria-current={lesson.url === currentUrl ? "page" : undefined}>
                    <span className="lesson-number">{lesson.number}</span> {lesson.title}
                  </Link>
                </li>
              ))}
            </ul>
          )}
        </li>
      ))}
    </ol>
  );
}
