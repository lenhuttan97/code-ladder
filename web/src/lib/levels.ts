export function visibleLevels<T extends { lessons: unknown[] }>(levels: T[]): T[] {
  const first = levels.findIndex((l) => l.lessons.length > 0);
  const last = levels.findLastIndex((l) => l.lessons.length > 0);
  return first < 0 ? [] : levels.slice(first, last + 1);
}

export function lessonUrl(group: string, track: string, number: string, slug: string): string {
  return `/${group}/${track}/${number}-${slug}`;
}
