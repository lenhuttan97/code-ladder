import Link from "next/link";
import { DocsShell } from "../components/DocsShell";
import { getCatalog } from "../content/compose";
import { vi } from "../messages/vi";

export default function Home() {
  const { tracks } = getCatalog();
  return (
    <DocsShell tracks={tracks}>
      <h1>{vi.siteName}</h1>
      <p className="lead">{vi.tagline}</p>
      <h2>{vi.tracksTitle}</h2>
      <table className="rows">
        <thead>
          <tr><th>{vi.columns.track}</th><th>{vi.columns.lessons}</th><th>{vi.columns.levels}</th></tr>
        </thead>
        <tbody>
          {tracks.map((track) => {
            const written = track.levels.filter((level) => level.lessons.length);
            return (
              <tr key={track.url}>
                <td><Link href={track.url}>{vi.trackName(track.group, track.track)}</Link></td>
                <td className="muted">{vi.lessonCount(written.reduce((sum, level) => sum + level.lessons.length, 0))}</td>
                <td>{written.map((level) => <span key={level.level} className="tag">{level.level}</span>)}</td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </DocsShell>
  );
}
