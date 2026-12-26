"use client";

import Link from "next/link";
import { useEffect, useRef } from "react";
import { decideDisclaimer } from "../lib/disclaimer";
import { vi } from "../messages/vi";

const COOKIE = "cl_ack";
// Module state lasts for one document load: client-side page changes never ask again.
let asked = false;
let open = false;

export function DisclaimerDialog() {
  const dialog = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    if (!asked) {
      asked = true;
      const [navigation] = performance.getEntriesByType("navigation") as PerformanceNavigationTiming[];
      const { clear, show } = decideDisclaimer({
        navigationType: navigation?.type ?? "navigate",
        referrer: document.referrer,
        host: location.host,
        acknowledged: document.cookie.split("; ").includes(`${COOKIE}=1`),
      });
      if (clear) document.cookie = `${COOKIE}=; Path=/; Max-Age=0; SameSite=Lax`;
      open = show;
    }
    if (open && !dialog.current!.open) dialog.current!.showModal();
  }, []);

  function acknowledge() {
    open = false;
    // Session cookie: gone when the browser closes.
    document.cookie = `${COOKIE}=1; Path=/; SameSite=Lax`;
  }

  return (
    <dialog ref={dialog} className="disclaimer" aria-labelledby="disclaimer-title" onClose={acknowledge}>
      <img src="/mascot/neutral.svg" alt="" width={96} height={96} loading="lazy" />
      <h2 id="disclaimer-title">{vi.disclaimerTitle}</h2>
      <p>{vi.disclaimerShort}</p>
      <form method="dialog">
        <button type="submit" autoFocus>{vi.understood}</button>
      </form>
      <Link href="/gioi-thieu" onClick={() => dialog.current!.close()}>{vi.about}</Link>
    </dialog>
  );
}
