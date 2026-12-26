"use client";

import { useEffect, useState } from "react";
import type { Scene } from "../content/types";
import { vi } from "../messages/vi";

export function SceneStepper({ scene }: { scene: Scene }) {
  const tags = scene.tags ?? [];
  const steps = Math.max(0, ...[...scene.items, ...tags].map((part) => part.step));
  const [step, setStep] = useState(1);
  // Without JavaScript nothing is dimmed, so the whole diagram stays readable.
  const [ready, setReady] = useState(false);
  useEffect(() => setReady(true), []);
  const stepping = steps > 1;
  const shown = ready && stepping ? step : steps;
  // Each name sits on the block of its latest move.
  const names = new Map(tags.filter((tag) => tag.step <= shown).map((tag) => [tag.t, tag.on]));

  const figure = (
    <figure className="scene">
      <figcaption>{scene.title}</figcaption>
      <ol className={`scene-${scene.kind}`}>
        {scene.items.map((item, i) => (
          <li key={i} className={`c-${item.c ?? (i % 6) + 1}${item.step > shown ? " is-waiting" : ""}`}>
            {[...names].filter(([, on]) => on === i).map(([name]) => <span key={name} className="scene-tag">{name}</span>)}
            <span className="scene-main">{item.t}</span>
            {item.s && <span className="scene-sub">{item.s}</span>}
          </li>
        ))}
      </ol>
      {scene.loop && <p className="scene-loop">↺ {vi.repeats}</p>}
      {scene.note && <p className="scene-loop">{scene.note}</p>}
      {stepping && (
        <div className="scene-controls">
          {/* aria-disabled, not disabled: a disabled button would drop keyboard focus. */}
          <button type="button" onClick={() => setStep(Math.max(1, step - 1))} aria-disabled={step <= 1}>{vi.stepBack}</button>
          <span aria-live="polite">{vi.stepCount(step, steps)}</span>
          <button type="button" onClick={() => setStep(Math.min(steps, step + 1))} aria-disabled={step >= steps}>{vi.stepNext}</button>
        </div>
      )}
    </figure>
  );
  if (!scene.answer) return figure;
  return (
    <details className="scene-answer">
      <summary>{vi.showAnswer}</summary>
      {figure}
    </details>
  );
}
