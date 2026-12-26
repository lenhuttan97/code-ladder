export type Level = "L0" | "L1" | "L2" | "L3" | "L4";

export interface RoadmapRow { number: string; slug: string; title: string; goal: string; level: Level }
export interface RoadmapLevel { level: Level; name: string; goal: string; rows: RoadmapRow[] }
export interface Roadmap { group: string; track: string; levels: RoadmapLevel[] }

export interface CodeFile { path: string; language: string; content: string; isSolution: boolean }
export interface QuizItem { question: string; answer: string }

export interface LessonSource {
  group: string; track: string; level: Level; number: string; slug: string;
  title: string; status: string; prereqs: string[];
  body: string; quizIntro: string; quiz: QuizItem[]; files: CodeFile[]; scenes: Scene[];
  youtubeId: string | null; tiktokUrl: string | null;
}

export interface LessonRef { url: string; number: string; title: string; level: Level }
export interface Prereq { label: string; url: string | null }
export interface Lesson extends LessonSource {
  url: string; goal: string; prereqLinks: Prereq[]; prev: LessonRef | null; next: LessonRef | null;
}
export interface TrackLevel { level: Level; name: string; goal: string; lessons: Lesson[] }
export interface Track { group: string; track: string; url: string; levels: TrackLevel[] }
export interface Catalog { tracks: Track[] }

export interface SceneItem { t: string; s?: string; step: number; c?: string }  // step 0 is visible from the start
export interface Scene {
  kind: "flow" | "stack" | "boxes"; title: string; loop?: boolean; items: SceneItem[];
  section?: { heading: string; n: number };  // the lesson heading it sits under
  tags?: { t: string; on: number; step: number }[];  // names on a box; a later entry moves the name
  note?: string;
  answer?: boolean;  // answers a question, so it starts closed
}
