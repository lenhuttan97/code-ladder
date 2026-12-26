import type { Metadata } from "next";
import localFont from "next/font/local";
import type { ReactNode } from "react";
import { DisclaimerDialog } from "../components/DisclaimerDialog";
import { SiteFooter } from "../components/SiteFooter";
import { vi } from "../messages/vi";
import "../styles/globals.css";

const body = localFont({ src: "../fonts/Inter-VF.ttf", variable: "--font-body", display: "swap" });
const mono = localFont({ src: "../fonts/JetBrainsMono-VF.ttf", variable: "--font-mono", display: "swap" });

// Runs before the first paint so a saved theme or sidebar width never flashes.
const themeScript = `try{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.dataset.theme=t;if(localStorage.getItem("sidebar")==="collapsed")document.documentElement.dataset.sidebar="collapsed"}catch(e){}`;

export const metadata: Metadata = {
  title: { default: vi.siteName, template: `%s | ${vi.siteName}` },
  description: vi.tagline,
  icons: { icon: "/favicon.svg" },
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="vi" className={`${body.variable} ${mono.variable}`} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body>
        <a href="#content" className="skip">{vi.skipToContent}</a>
        {children}
        <SiteFooter />
        <DisclaimerDialog />
      </body>
    </html>
  );
}
