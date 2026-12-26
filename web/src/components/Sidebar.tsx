import Link from "next/link";
import type { Track } from "../content/types";
import { vi } from "../messages/vi";
import { Ladder } from "./Ladder";

// A popover on narrow screens; CSS turns it into a fixed column on wide ones.
export function Sidebar({ tracks, current, currentUrl }: { tracks: Track[]; current: Track; currentUrl?: string }) {
  return (
    <>
      <button type="button" className="sidebar-button" popoverTarget="sidebar">{vi.lessonList}</button>
      <nav id="sidebar" className="sidebar" popover="auto" aria-label={vi.lessonList}>
        <ul>
          {tracks.map((track) => (
            <li key={track.url}>
              <Link href={track.url} aria-current={!currentUrl && track.url === current.url ? "page" : undefined}>
                {vi.trackName(track.group, track.track)}
              </Link>
              {track.url === current.url && <Ladder levels={track.levels} currentUrl={currentUrl} compact />}
            </li>
          ))}
        </ul>
      </nav>
    </>
  );
}
