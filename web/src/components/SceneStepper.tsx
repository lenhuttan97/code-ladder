"use client";

import { useEffect, useState } from "react";
import type { Scene } from "../content/types";
import { vi } from "../messages/vi";

export function SceneStepper({ scene }: { scene: Scene }) {
  const steps = Math.max(0, ...scene.items.map((item) => item.step));
  const [step, setStep] = useState(1);
  // Without JavaScript nothing is dimmed, so the whole diagram stays readable.
  const [ready, setReady] = useState(false);
  useEffect(() => setReady(true), []);

  return (
    <figure className="scene">
      <figcaption>{scene.title}</figcaption>
      <ol className={`scene-${scene.kind}`}>
        {scene.items.map((item, i) => (
          <li key={i} className={`c-${item.c ?? (i % 6) + 1}${ready && item.step > step ? " is-waiting" : ""}`}>
            <span className="scene-main">{item.t}</span>
            {item.s && <span className="scene-sub">{item.s}</span>}
          </li>
        ))}
      </ol>
      {scene.loop && <p className="scene-loop">↺ {vi.repeats}</p>}
      {steps > 0 && (
        <div className="scene-controls">
          <button type="button" onClick={() => setStep(Math.max(1, step - 1))} disabled={step <= 1}>{vi.stepBack}</button>
          <span aria-live="polite">{vi.stepCount(step, steps)}</span>
          <button type="button" onClick={() => setStep(Math.min(steps, step + 1))} disabled={step >= steps}>{vi.stepNext}</button>
        </div>
      )}
    </figure>
  );
}
