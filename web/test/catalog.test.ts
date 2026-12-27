import path from "node:path";
import { describe, expect, it } from "vitest";
import { DefaultCatalogBuilder } from "../src/content/services/impl/DefaultCatalogBuilder";
import { FsLessonReader } from "../src/content/services/impl/FsLessonReader";
import { MarkdownRoadmapParser } from "../src/content/services/impl/MarkdownRoadmapParser";
import type { Level, LessonSource, Roadmap } from "../src/content/types";
import { fixtureRepo } from "./fixtureRepo";

const row = (level: Level, number: string) => ({ level, number, slug: `s${number}`, title: `T${number}`, goal: `G${number}` });
const roadmap: Roadmap = {
  group: "java", track: "core",
  levels: ([["L0", ["000"]], ["L1", ["002", "001"]], ["L2", ["003"]], ["L3", ["004"]], ["L4", ["005"]]] as const)
    .map(([level, numbers]) => ({ level, name: `N${level}`, goal: "", rows: numbers.map((n) => row(level, n)) })),
};
const lesson = (level: Level, number: string, prereqs: string[] = []): LessonSource => ({
  group: "java", track: "core", level, number, slug: `s${number}`, title: `Lesson ${number}`, status: "verified",
  prereqs, body: "", quizIntro: "", quiz: [], files: [], scenes: [], youtubeId: null, tiktokUrl: null,
});

const root = fixtureRepo({ "roadmap/java/core.md": "x" });
const build = (lessons: LessonSource[]) =>
  new DefaultCatalogBuilder(root, { parse: () => roadmap }, { readAll: () => lessons }).build();

const written = [
  lesson("L1", "001", ["tracks/java/core/L1-junior/002-s002", "tracks/java/core/L4-master/099-gone"]),
  lesson("L1", "002"),
  lesson("L3", "004"),
];

describe("DefaultCatalogBuilder", () => {
  const track = build(written).tracks[0]!;
  const [second, first] = [track.levels[0]!.lessons[1]!, track.levels[0]!.lessons[0]!];

  it("orders lessons by roadmap and hides unwritten rows", () => {
    expect(track.levels[0]!.lessons.map((l) => l.number)).toEqual(["002", "001"]);
  });

  it("keeps an empty level only between two written levels", () => {
    expect(track.levels.map((l) => [l.level, l.lessons.length])).toEqual([["L1", 2], ["L2", 0], ["L3", 1]]);
    expect(track.url).toBe("/java/core");
  });

  it("links prev and next across levels, skipping the gap", () => {
    expect(first.prev).toBeNull();
    expect(second.next).toEqual({ url: "/java/core/004-s004", number: "004", title: "Lesson 004", level: "L3" });
    expect(track.levels[2]!.lessons[0]!.prev?.number).toBe("001");
  });

  it("links a written prerequisite and leaves a missing one as plain label", () => {
    expect(second.prereqLinks).toEqual([
      { label: "java/core#002", url: "/java/core/002-s002" },
      { label: "java/core#099", url: null },
    ]);
  });

  it("takes the lesson goal from the roadmap row", () => {
    expect(first).toMatchObject({ goal: "G002", url: "/java/core/002-s002" });
  });

  it("omits tracks without lessons", () => {
    expect(build([]).tracks).toEqual([]);
  });

  it("throws when a lesson folder is not in the roadmap", () => {
    expect(() => build([lesson("L0", "099")])).toThrow(/tracks\/java\/core\/L0\/099-s099/);
    expect(() => build([lesson("L2", "000")])).toThrow(/000-s000/);
  });

  it("holds every lesson of the repository", () => {
    const repo = path.resolve(import.meta.dirname, "../..");
    const reader = new FsLessonReader(repo);
    const catalog = new DefaultCatalogBuilder(repo, new MarkdownRoadmapParser(), reader).build();
    const count = catalog.tracks.flatMap((t) => t.levels.flatMap((l) => l.lessons)).length;
    expect(count).toBe(reader.readAll().length);
  });
});
