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
    <fieldset className="theme-switch">
      <legend className="visually-hidden">{vi.theme.label}</legend>
      {(["light", "dark", "system"] as const).map((value) => (
        <label key={value}>
          <input type="radio" name="theme" value={value} checked={theme === value} onChange={() => choose(value)} />
          <span>{vi.theme[value]}</span>
        </label>
      ))}
    </fieldset>
  );
}
