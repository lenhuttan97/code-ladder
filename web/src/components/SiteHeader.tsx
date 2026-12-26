import Link from "next/link";
import { vi } from "../messages/vi";
import { ThemeSwitch } from "./ThemeSwitch";

export function SiteHeader() {
  return (
    <header className="site-header">
      <Link href="/" className="brand">{vi.siteName}</Link>
      <Link href="/gioi-thieu" className="header-link">{vi.about}</Link>
      <ThemeSwitch />
    </header>
  );
}
