"use client";

import { useEffect, useState } from "react";
import { vi } from "../messages/vi";

type Theme = "light" | "dark" | "system";

export function ThemeSwitch() {
  const [theme, setTheme] = useState<Theme>("system");

  useEffect(() => {
    setTheme((document.documentElement.dataset.theme as Theme) ?? "system");
  }, []);

  function choose(next: Theme) {
    setTheme(next);
    const root = document.documentElement;
    if (next === "system") delete root.dataset.theme;
    else root.dataset.theme = next;
    try {
      localStorage.setItem("theme", next);
    } catch {
      // Storage blocked: the choice still applies until the page is closed.
    }
  }

  return (
    <label className="theme-switch">
      {vi.theme.label}{" "}
      <select value={theme} onChange={(event) => choose(event.target.value as Theme)}>
        {(["light", "dark", "system"] as const).map((value) => <option key={value} value={value}>{vi.theme[value]}</option>)}
      </select>
    </label>
  );
}
