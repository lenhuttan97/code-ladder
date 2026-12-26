import Link from "next/link";
import { DocsShell } from "../components/DocsShell";
import { GroupIcon } from "../components/GroupIcon";
import { getCatalog } from "../content/compose";
import { vi } from "../messages/vi";

export default function Home() {
  const { tracks } = getCatalog();
  const lessons = tracks.flatMap((track) => track.levels.flatMap((level) => level.lessons));
  const text = vi.home;
  const toc = [
    { id: "muc-dich", text: text.goalsTitle },
    { id: "lo-trinh", text: vi.tracksTitle },
    { id: "cac-bac", text: text.levelsTitle },
    { id: "bai-hoc", text: text.lessonTitle },
    { id: "cach-hoc", text: text.howTitle },
  ];

  return (
    <DocsShell tracks={tracks} toc={toc}>
      <h1>{vi.siteName}</h1>
      <p className="lead">{text.lead}</p>
      <p>{text.stats(lessons.length, tracks.length)}</p>
      <p className="actions">
        <a href="#lo-trinh" className="button-link">{text.start}</a>
        <Link href="/gioi-thieu">{vi.about}</Link>
      </p>

      <h2 id="muc-dich">{text.goalsTitle}</h2>
      <ul>{text.goals.map((goal) => <li key={goal}>{goal}</li>)}</ul>

      <h2 id="lo-trinh">{vi.tracksTitle}</h2>
      <table className="rows">
        <thead>
          <tr><th>{vi.columns.track}</th><th>{vi.columns.lessons}</th><th>{vi.columns.levels}</th></tr>
        </thead>
        <tbody>
          {tracks.map((track) => {
            const written = track.levels.filter((level) => level.lessons.length);
            return (
              <tr key={track.url}>
                <td>
                  <Link href={track.url} className="track-link">
                    <GroupIcon group={track.group} /> {vi.trackName(track.group, track.track)}
                  </Link>
                </td>
                <td className="muted">{vi.lessonCount(written.reduce((sum, level) => sum + level.lessons.length, 0))}</td>
                <td>{written.map((level) => <span key={level.level} className="tag">{level.level}</span>)}</td>
              </tr>
            );
          })}
        </tbody>
      </table>

      <h2 id="cac-bac">{text.levelsTitle}</h2>
      <table className="rows rows-wide">
        <thead><tr>{text.levelsColumns.map((column) => <th key={column}>{column}</th>)}</tr></thead>
        <tbody>
          {text.levels.map(([level, name, goal]) => (
            <tr key={level}><td className="number">{level}</td><td>{name}</td><td className="muted">{goal}</td></tr>
          ))}
        </tbody>
      </table>

      <h2 id="bai-hoc">{text.lessonTitle}</h2>
      <ul>{text.lessonParts.map(([name, what]) => <li key={name}><strong>{name}:</strong> {what}.</li>)}</ul>

      <h2 id="cach-hoc">{text.howTitle}</h2>
      <ol>{text.how.map((step) => <li key={step}>{step}</li>)}</ol>
      <p className="muted">{text.sources}</p>
    </DocsShell>
  );
}
