"use client";

import { useState } from "react";
import { vi } from "../messages/vi";

export function CopyButton({ text }: { text: string }) {
  const [copied, setCopied] = useState(false);

  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Clipboard blocked (some in-app browsers): the code can still be selected by hand.
    }
  }

  return <button type="button" onClick={copy} aria-live="polite">{copied ? vi.copied : vi.copy}</button>;
}
