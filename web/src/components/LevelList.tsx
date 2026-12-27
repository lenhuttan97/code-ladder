import Link from "next/link";
import type { TrackLevel } from "../content/types";
import { inlineCode } from "../lib/inline";
import { vi } from "../messages/vi";

export function LevelList({ levels }: { levels: TrackLevel[] }) {
  return levels.map(({ level, name, goal, lessons }) => (
    <section key={level} id={level} className="level">
      <h2>{level} {name}</h2>
      {goal && <p className="level-goal">{goal}</p>}
      {lessons.length === 0 ? <p className="muted">{vi.noLessons}</p> : (
        <table className="rows">
          <thead>
            <tr><th>{vi.columns.number}</th><th>{vi.columns.lesson}</th><th>{vi.columns.goal}</th></tr>
          </thead>
          <tbody>
            {lessons.map((lesson) => (
              <tr key={lesson.url}>
                <td className="number">{lesson.number}</td>
                <td><Link href={lesson.url}>{inlineCode(lesson.title)}</Link></td>
                <td className="muted">{inlineCode(lesson.goal)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  ));
}
