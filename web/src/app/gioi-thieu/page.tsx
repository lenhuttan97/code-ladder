import type { Metadata } from "next";
import { SiteHeader } from "../../components/SiteHeader";
import { vi } from "../../messages/vi";

export const metadata: Metadata = { title: vi.about };

export default function About() {
  return (
    <>
      <SiteHeader />
      <main id="content" className="page prose">
        <h1>{vi.about}</h1>
        <p>{vi.aboutIntro}</p>
        <h2>{vi.disclaimerTitle}</h2>
        <ul>{vi.disclaimerPoints.map((point) => <li key={point}>{point}</li>)}</ul>
      </main>
    </>
  );
}
