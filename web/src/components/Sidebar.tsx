import Link from "next/link";
import type { Track } from "../content/types";
import { vi } from "../messages/vi";
import { SidebarCollapse } from "./SidebarCollapse";

// A popover on narrow screens; CSS turns it into a fixed column on wide ones.
export function Sidebar({ tracks, current, currentUrl }: { tracks: Track[]; current?: Track; currentUrl?: string }) {
  return (
    <>
      <button type="button" className="sidebar-button" popoverTarget="sidebar">
        <span aria-hidden="true">☰</span> {vi.menu}
      </button>
      <nav id="sidebar" className="sidebar" popover="auto" aria-label={vi.menu}>
        <SidebarCollapse />
        {current ? <Lessons track={current} currentUrl={currentUrl} /> : <Tracks tracks={tracks} />}
      </nav>
    </>
  );
}

function Tracks({ tracks }: { tracks: Track[] }) {
  return [...Map.groupBy(tracks, (track) => track.group)].map(([group, list]) => (
    <details key={group} open>
      <summary className="sidebar-heading">{vi.groups[group] ?? group}</summary>
      <ul>
        {list.map((track) => <li key={track.url}><Link href={track.url}>{track.track}</Link></li>)}
      </ul>
    </details>
  ));
}

function Lessons({ track, currentUrl }: { track: Track; currentUrl?: string }) {
  return (
    <>
      <div className="sidebar-title">
        <Link href="/" aria-label={vi.goHome}>‹</Link>
        <Link href={track.url}>{vi.trackName(track.group, track.track)}</Link>
      </div>
      {track.levels.map(({ level, name, lessons }) => (
        <details key={level} open>
          <summary className="sidebar-heading">{level} {name}</summary>
          {lessons.length === 0 ? <p className="sidebar-empty">{vi.noLessons}</p> : (
            <ul>
              {lessons.map((lesson) => (
                <li key={lesson.url}>
                  <Link href={lesson.url} aria-current={lesson.url === currentUrl ? "page" : undefined}>{lesson.title}</Link>
                </li>
              ))}
            </ul>
          )}
        </details>
      ))}
    </>
  );
}
