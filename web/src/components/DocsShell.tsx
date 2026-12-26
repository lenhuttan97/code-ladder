import type { ReactNode } from "react";
import type { Track } from "../content/types";
import { Sidebar } from "./Sidebar";
import { SiteHeader } from "./SiteHeader";
import { Toc } from "./Toc";

export function DocsShell({ tracks, current, currentUrl, toc, children }: {
  tracks: Track[]; current?: Track; currentUrl?: string; toc?: { id: string; text: string; sub?: boolean }[]; children: ReactNode;
}) {
  return (
    <>
      <SiteHeader />
      <div className="shell">
        <Sidebar tracks={tracks} current={current} currentUrl={currentUrl} />
        <main id="content">{children}</main>
        {toc && <Toc items={toc} />}
      </div>
    </>
  );
}
