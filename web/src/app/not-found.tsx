import Link from "next/link";
import { SiteHeader } from "../components/SiteHeader";
import { vi } from "../messages/vi";

export default function NotFound() {
  return (
    <>
      <SiteHeader />
      <main id="content" className="page not-found">
        <img src="/mascot/oops.svg" alt="" width={160} height={160} loading="lazy" />
        <h1>{vi.notFound}</h1>
        <Link href="/" className="button-link">{vi.goHome}</Link>
      </main>
    </>
  );
}
