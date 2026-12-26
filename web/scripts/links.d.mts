export function lessonUrls(repoRoot: string): string[];
export function findLesson(urls: string[], query: string): string;
export function liveRedirects(redirects: { source: string; destination: string }[], urls: string[]): string[];
export function missingLinks(published: string[], urls: string[], redirectSources: string[]): string[];
