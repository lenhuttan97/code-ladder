import Link from "next/link";
import { vi } from "../messages/vi";

export function SiteFooter() {
  return (
    <footer className="site-footer">
      {vi.footerNote} <Link href="/gioi-thieu">{vi.about}</Link>
    </footer>
  );
}
