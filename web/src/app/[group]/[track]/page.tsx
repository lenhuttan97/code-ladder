import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Ladder } from "../../../components/Ladder";
import { Sidebar } from "../../../components/Sidebar";
import { SiteHeader } from "../../../components/SiteHeader";
import { getCatalog } from "../../../content/compose";
import { vi } from "../../../messages/vi";

type Props = { params: Promise<{ group: string; track: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return getCatalog().tracks.map(({ group, track }) => ({ group, track }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { name, count } = await find(params);
  return { title: name, description: vi.trackDescription(name, count) };
}

export default async function TrackPage({ params }: Props) {
  const { track, name } = await find(params);
  return (
    <>
      <SiteHeader />
      <div className="with-sidebar">
        <Sidebar tracks={getCatalog().tracks} current={track} />
        <main id="content">
          <h1>{name}</h1>
          <Ladder levels={track.levels} />
        </main>
      </div>
    </>
  );
}

async function find(params: Props["params"]) {
  const wanted = await params;
  const track = getCatalog().tracks.find((t) => t.group === wanted.group && t.track === wanted.track);
  if (!track) notFound();
  const count = track.levels.reduce((sum, level) => sum + level.lessons.length, 0);
  return { track, name: vi.trackName(track.group, track.track), count };
}
