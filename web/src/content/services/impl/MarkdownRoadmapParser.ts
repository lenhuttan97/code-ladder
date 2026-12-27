import type { Level, Roadmap, RoadmapLevel } from "../../types";
import type { RoadmapParser } from "../roadmapParser";

const LEVEL_HEADING = /^## (L[0-4]) — (\w+)/;
const GOAL = /^Mục tiêu bậc:\s*(.*)$/;
const LESSON_CELL = /^`([A-Za-z0-9-]+)` — (.+)$/;

export class MarkdownRoadmapParser implements RoadmapParser {
  parse(group: string, track: string, markdown: string): Roadmap {
    const levels: RoadmapLevel[] = [];
    let current: RoadmapLevel | null = null;

    for (const line of markdown.split("\n")) {
      if (line.startsWith("## ")) {
        const heading = LEVEL_HEADING.exec(line);
        current = heading ? { level: heading[1] as Level, name: heading[2]!, goal: "", rows: [] } : null;
        if (current) levels.push(current);
        continue;
      }
      if (!current) continue;

      const goal = GOAL.exec(line);
      if (goal) current.goal = goal[1]!.trim();
      if (!line.startsWith("|")) continue;

      const [number = "", lesson = "", lessonGoal = ""] = cells(line);
      const match = LESSON_CELL.exec(lesson);
      if (/^\d{3}$/.test(number) && match) {
        current.rows.push({
          number, slug: match[1]!, title: match[2]!.trim(), goal: lessonGoal, level: current.level,
        });
      }
    }
    return { group, track, levels };
  }
}

function cells(row: string): string[] {
  return row.split(/(?<!\\)\|/).slice(1, -1).map((cell) => cell.trim().replaceAll("\\|", "|"));
}
