import Link from "next/link";
import { SiteHeader } from "../components/SiteHeader";
import { getCatalog } from "../content/compose";
import { vi } from "../messages/vi";

export default function Home() {
  const groups = Map.groupBy(getCatalog().tracks, (track) => track.group);
  return (
    <>
      <SiteHeader />
      <main id="content">
        <h1>{vi.siteName}</h1>
        <p>{vi.tagline}</p>
        {[...groups].map(([group, tracks]) => (
          <section key={group}>
            <h2>{vi.groups[group] ?? group}</h2>
            <ul className="track-list">
              {tracks.map((track) => {
                const written = track.levels.filter((level) => level.lessons.length);
                const count = written.reduce((sum, level) => sum + level.lessons.length, 0);
                return (
                  <li key={track.url}>
                    <Link href={track.url}>{track.track}</Link>
                    <span className="muted">{vi.lessonCount(count)}</span>
                    <span className="muted">{written.map((level) => level.level).join(" ")}</span>
                  </li>
                );
              })}
            </ul>
          </section>
        ))}
      </main>
    </>
  );
}
