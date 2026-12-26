import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { CodeFiles } from "../../../../components/CodeFiles";
import { LessonNav } from "../../../../components/LessonNav";
import { SceneStepper } from "../../../../components/SceneStepper";
import { Quiz } from "../../../../components/Quiz";
import { YouTubeEmbed } from "../../../../components/YouTubeEmbed";
import { DocsShell } from "../../../../components/DocsShell";
import { getCatalog, getMarkdownRenderer } from "../../../../content/compose";
import { fileToOpen } from "../../../../lib/codeFiles";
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
  const markdown = getMarkdownRenderer();
  const { content, headings } = await markdown.render(lesson.body);
  const block = async (text: string) => (await markdown.render(text)).content;
  const files = await Promise.all(lesson.files.map(async ({ path, content: code, language, isSolution }) => (
    { path, isSolution, node: await markdown.highlight(code, language) }
  )));
  const quiz = await Promise.all(lesson.quiz.map(async ({ question, answer }) => (
    { question: await block(question), answer: await block(answer) }
  )));
  const toc = [
    ...headings,
    ...(lesson.scenes.length ? [{ id: "so-do", text: vi.diagrams }] : []),
    ...(files.length ? [{ id: "code-vi-du", text: vi.codeExamples }] : []),
    ...(quiz.length ? [{ id: "quiz", text: vi.quiz }] : []),
  ];

  return (
    <DocsShell tracks={getCatalog().tracks} current={track} currentUrl={lesson.url} toc={toc}>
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
        {lesson.youtubeId && <YouTubeEmbed id={lesson.youtubeId} />}
        {lesson.tiktokUrl && <p><a href={lesson.tiktokUrl} rel="noopener">{vi.watchTikTok}</a></p>}
        <details className="toc-inline">
          <summary>{vi.onThisPage}</summary>
          <ul>{toc.map(({ id, text }) => <li key={id}><a href={`#${id}`}>{text}</a></li>)}</ul>
        </details>
        {content}
        {lesson.scenes.length > 0 && (
          <section>
            <h2 id="so-do">{vi.diagrams}</h2>
            {lesson.scenes.map((scene, i) => <SceneStepper key={`${lesson.url}-${i}`} scene={scene} />)}
          </section>
        )}
        <CodeFiles files={files} open={fileToOpen(files, lesson.body)} />
        <Quiz intro={lesson.quizIntro ? await block(lesson.quizIntro) : null} items={quiz} />
        <LessonNav prev={lesson.prev} next={lesson.next} />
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
