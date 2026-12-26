import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { DocsShell } from "../../../../components/DocsShell";
import { getCatalog, getMarkdownRenderer } from "../../../../content/compose";
import { inlineCode } from "../../../../lib/inline";
import { vi } from "../../../../messages/vi";

type Props = { params: Promise<{ group: string; track: string; lesson: string }> };

export const dynamicParams = false;

export function generateStaticParams() {
  return getCatalog().tracks.flatMap(({ group, track, levels }) =>
    levels.flatMap((level) => level.lessons.map((l) => ({ group, track, lesson: `${l.number}-${l.slug}` }))),
  );
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { lesson } = await find(params);
  const title = lesson.title.replaceAll("`", "");
  const description = lesson.goal.replaceAll("`", "");
  return { title, description, openGraph: { title, description, type: "article", siteName: vi.siteName } };
}

export default async function LessonPage({ params }: Props) {
  const { track, level, lesson } = await find(params);
  const { content, headings } = await getMarkdownRenderer().render(lesson.body);
  return (
    <DocsShell tracks={getCatalog().tracks} current={track} currentUrl={lesson.url} toc={headings}>
      <article className="lesson">
        <h1>{inlineCode(lesson.title)}</h1>
        <p className="muted">
          <Link href={`${track.url}#${level.level}`}>{vi.trackName(track.group, track.track)}</Link>
          {" "}<span className="tag">{level.level} {level.name}</span>
        </p>
        {lesson.prereqLinks.length > 0 && (
          <p className="prereqs">
            {vi.prereqs}: {lesson.prereqLinks.map(({ label, url }) => (
              <span key={label} className="tag">{url ? <Link href={url}>{label}</Link> : label}</span>
            ))}
          </p>
        )}
        {content}
      </article>
    </DocsShell>
  );
}

async function find(params: Props["params"]) {
  const wanted = await params;
  const track = getCatalog().tracks.find((t) => t.group === wanted.group && t.track === wanted.track);
  for (const level of track?.levels ?? []) {
    const lesson = level.lessons.find((l) => `${l.number}-${l.slug}` === wanted.lesson);
    if (lesson) return { track: track!, level, lesson };
  }
  notFound();
}
