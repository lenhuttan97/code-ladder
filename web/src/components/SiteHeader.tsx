import Link from "next/link";
import { vi } from "../messages/vi";
import { ThemeSwitch } from "./ThemeSwitch";

export function SiteHeader({ trail = [] }: { trail?: { label: string; url?: string }[] }) {
  return (
    <header className="site-header">
      <Link href="/" className="brand">{vi.siteName}</Link>
      <ol className="trail">
        {trail.map(({ label, url }) => <li key={label}>{url ? <Link href={url}>{label}</Link> : label}</li>)}
      </ol>
      <ThemeSwitch />
    </header>
  );
}
