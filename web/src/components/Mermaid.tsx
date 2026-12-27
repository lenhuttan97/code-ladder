"use client";

import { useEffect, useRef } from "react";

export function Mermaid({ code }: { code: string }) {
  const box = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const root = document.documentElement;
    const media = matchMedia("(prefers-color-scheme: dark)");

    async function draw() {
      try {
        const { default: mermaid } = await import("mermaid");
        const dark = root.dataset.theme ? root.dataset.theme === "dark" : media.matches;
        mermaid.initialize({ startOnLoad: false, suppressErrorRendering: true, theme: dark ? "dark" : "neutral" });
        const { svg } = await mermaid.render(`mermaid-${crypto.randomUUID()}`, code);
        if (box.current) box.current.innerHTML = svg;
      } catch (error) {
        // The diagram source stays visible as text.
        console.error("Mermaid diagram failed", error);
      }
    }

    void draw();
    const observer = new MutationObserver(draw);
    observer.observe(root, { attributeFilter: ["data-theme"] });
    media.addEventListener("change", draw);
    return () => {
      observer.disconnect();
      media.removeEventListener("change", draw);
    };
  }, [code]);

  return <div className="mermaid-diagram" ref={box}><pre>{code}</pre></div>;
}
