import type { LessonSource } from "../types";

export interface LessonReader {
  readAll(): LessonSource[];
}
