import type { Roadmap } from "../types";

export interface RoadmapParser {
  parse(group: string, track: string, markdown: string): Roadmap;
}
