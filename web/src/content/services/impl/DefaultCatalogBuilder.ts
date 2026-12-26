import { readFileSync } from "node:fs";
import path from "node:path";
import { lessonUrl, visibleLevels } from "../../../lib/levels";
import type { Catalog, Lesson, LessonRef, LessonSource, Prereq, Track } from "../../types";
import type { CatalogBuilder } from "../catalogBuilder";
import type { LessonReader } from "../lessonReader";
import type { RoadmapParser } from "../roadmapParser";

// Learning order; tracks not listed here come last, by name.
const TRACK_ORDER = [
  "java/core", "java/spring", "java/spring-boot", "python/core", "python/fastapi", "python/django",
  "nodejs/javascript", "nodejs/core", "nodejs/express", "nodejs/nestjs",
  "database/core", "database/postgresql", "database/mysql", "database/redis",
  "queue/core", "queue/rabbitmq", "queue/kafka", "react/core", "react/nextjs",
  "react-native/core", "react-native/expo", "llm/core", "dsa/core", "git/core",
];

export class DefaultCatalogBuilder implements CatalogBuilder {
  constructor(
    private readonly repoRoot: string,
    private readonly roadmaps: RoadmapParser,
    private readonly lessons: LessonReader,
  ) {}

  build(): Catalog {
    const sources = this.lessons.readAll();
    const written = new Set(sources.map(urlOf));
    const byTrack = Map.groupBy(sources, (s) => `${s.group}/${s.track}`);
    const rank = (name: string) => (TRACK_ORDER.indexOf(name) + 1) || TRACK_ORDER.length + 1;
    const names = [...byTrack.keys()].sort((a, b) => rank(a) - rank(b) || a.localeCompare(b));
    return { tracks: names.map((name) => this.buildTrack(byTrack.get(name)!, written)) };
  }

  private buildTrack(sources: LessonSource[], written: Set<string>): Track {
    const { group, track } = sources[0]!;
    const file = path.join(this.repoRoot, "roadmap", group, `${track}.md`);
    const roadmap = this.roadmaps.parse(group, track, readFileSync(file, "utf8"));
    const unplaced = new Map(sources.map((s) => [`${s.level}/${s.number}-${s.slug}`, s]));

    const levels = roadmap.levels.map(({ level, name, goal, rows }) => ({
      level, name, goal,
      lessons: rows.flatMap((row): Lesson[] => {
        const key = `${level}/${row.number}-${row.slug}`;
        const source = unplaced.get(key);
        if (!source) return [];
        unplaced.delete(key);
        return [{
          ...source, url: urlOf(source), goal: row.goal,
          prereqLinks: source.prereqs.map((p) => prereq(p, written)), prev: null, next: null,
        }];
      }),
    }));
    if (unplaced.size) {
      const missing = [...unplaced.keys()].map((key) => `tracks/${group}/${track}/${key}`);
      throw new Error(`Not listed in ${file}: ${missing.join(", ")}`);
    }

    const ordered = levels.flatMap((l) => l.lessons);
    ordered.forEach((lesson, i) => {
      lesson.prev = ref(ordered[i - 1]);
      lesson.next = ref(ordered[i + 1]);
    });
    return { group, track, url: `/${group}/${track}`, levels: visibleLevels(levels) };
  }
}

function urlOf(s: LessonSource): string {
  return lessonUrl(s.group, s.track, s.number, s.slug);
}

function ref(lesson: Lesson | undefined): LessonRef | null {
  if (!lesson) return null;
  const { url, number, title, level } = lesson;
  return { url, number, title, level };
}

function prereq(value: string, written: Set<string>): Prereq {
  const match = /^tracks\/([^/]+)\/([^/]+)\/[^/]+\/(\d{3})-([^/]+)$/.exec(value);
  if (!match) return { label: value, url: null };
  const [, group, track, number, slug] = match as unknown as [string, string, string, string, string];
  const url = lessonUrl(group, track, number, slug);
  return { label: `${group}/${track}#${number}`, url: written.has(url) ? url : null };
}
