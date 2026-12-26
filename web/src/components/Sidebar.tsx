import Link from "next/link";
import type { ReactNode } from "react";
import type { Track } from "../content/types";
import { inlineCode } from "../lib/inline";
import { vi } from "../messages/vi";
import { GroupIcon } from "./GroupIcon";
import { SidebarCollapse } from "./SidebarCollapse";

// A popover on narrow screens; CSS turns it into a fixed column on wide ones.
export function Sidebar({ tracks, current, currentUrl }: { tracks: Track[]; current?: Track; currentUrl?: string }) {
  return (
    <>
      <button type="button" className="sidebar-button" popoverTarget="sidebar">
        <span aria-hidden="true">☰</span> {vi.menu}
      </button>
      <nav id="sidebar" className="sidebar" popover="auto" aria-label={vi.menu}>
        <div className="sidebar-top">
          <p>{vi.tracksTitle}</p>
          <SidebarCollapse />
        </div>
        <Rail tracks={tracks} current={current} />
        {current ? <Lessons track={current} currentUrl={currentUrl} /> : <Tracks tracks={tracks} />}
      </nav>
    </>
  );
}

// What stays visible when the column is collapsed.
function Rail({ tracks, current }: { tracks: Track[]; current?: Track }) {
  if (current) {
    const name = vi.trackName(current.group, current.track);
    return (
      <ul className="rail">
        <RailItem url="/" label={vi.home.short} mark={<span className="rail-mark">‹</span>} />
        <RailItem url={current.url} label={current.track} title={name} mark={<GroupIcon group={current.group} />} />
        {current.levels.map(({ level, name: levelName }) => (
          <RailItem key={level} url={`${current.url}#${level}`} label={levelName} title={`${level} ${levelName}`} mark={<span className="rail-mark">{level}</span>} />
        ))}
      </ul>
    );
  }
  return (
    <ul className="rail">
      {[...Map.groupBy(tracks, (track) => track.group)].map(([group, [first]]) => (
        <RailItem key={group} url={first!.url} label={vi.groups[group] ?? group} mark={<GroupIcon group={group} />} />
      ))}
    </ul>
  );
}

function RailItem({ url, label, title, mark }: { url: string; label: string; title?: string; mark: ReactNode }) {
  return (
    <li>
      <Link href={url} title={title ?? label}>
        {mark}
        <span className="rail-label">{label}</span>
      </Link>
    </li>
  );
}

function Tracks({ tracks }: { tracks: Track[] }) {
  return [...Map.groupBy(tracks, (track) => track.group)].map(([group, list]) => (
    <details key={group} open>
      <summary className="sidebar-heading"><GroupIcon group={group} /> {vi.groups[group] ?? group}</summary>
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
        <GroupIcon group={track.group} />
        <Link href={track.url}>{vi.trackName(track.group, track.track)}</Link>
      </div>
      {track.levels.map(({ level, name, lessons }) => (
        <details key={level} open>
          <summary className="sidebar-heading">{level} {name}</summary>
          {lessons.length === 0 ? <p className="sidebar-empty">{vi.noLessons}</p> : (
            <ul>
              {lessons.map((lesson) => (
                <li key={lesson.url}>
                  <Link href={lesson.url} aria-current={lesson.url === currentUrl ? "page" : undefined}>{inlineCode(lesson.title)}</Link>
                </li>
              ))}
            </ul>
          )}
        </details>
      ))}
    </>
  );
}
