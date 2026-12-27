// Published links live in video descriptions, so none of them may silently disappear.
//   npm run link -- java/core/001   print the path of a lesson and record it
//   node scripts/links.mjs check    fail when a recorded path is gone and not redirected
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import matter from "gray-matter";

export function lessonUrls(repoRoot) {
  const tracks = path.join(repoRoot, "tracks");
  return readdirSync(tracks, { recursive: true, encoding: "utf8" })
    .map((file) => file.split(path.sep))
    .filter((parts) => parts.length === 5 && parts[4] === "lesson.md")
    .filter((parts) => matter(readFileSync(path.join(tracks, ...parts), "utf8")).data.status !== "draft")
    .map(([group, track, , lesson]) => `/${group}/${track}/${lesson}`)
    .sort();
}

export function findLesson(urls, query) {
  const found = urls.find((url) => url.startsWith(`/${query}-`) || url === `/${query}`);
  if (!found) throw new Error(`No lesson matches "${query}". Use <group>/<track>/<nnn>.`);
  return found;
}

export function liveRedirects(redirects, urls) {
  return redirects.filter((r) => urls.includes(r.destination)).map((r) => r.source);
}

export function missingLinks(published, urls, redirectSources) {
  const alive = new Set([...urls, ...redirectSources]);
  return published.filter((url) => !alive.has(url));
}

function main([command, query]) {
  const web = path.resolve(import.meta.dirname, "..");
  const read = (file) => JSON.parse(readFileSync(path.join(web, file), "utf8"));
  const urls = lessonUrls(path.join(web, ".."));
  const published = read("published-links.json");

  if (command === "check") {
    const redirects = existsSync(path.join(web, "vercel.json")) ? (read("vercel.json").redirects ?? []) : [];
    const missing = missingLinks(published, urls, liveRedirects(redirects, urls));
    if (missing.length) {
      console.error(`Published links are gone. Add a redirect in web/vercel.json for:\n${missing.join("\n")}`);
      process.exit(1);
    }
  } else if (command === "add" && query) {
    const url = findLesson(urls, query);
    const next = [...new Set([...published, url])].sort();
    writeFileSync(path.join(web, "published-links.json"), `${JSON.stringify(next, null, 2)}\n`);
    console.log(url);
  } else {
    console.error("Usage: links.mjs check | add <group>/<track>/<nnn>");
    process.exit(1);
  }
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) main(process.argv.slice(2));
