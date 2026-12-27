import type { ReactNode } from "react";
import { vi } from "../messages/vi";

export function Quiz({ intro, items }: { intro: ReactNode; items: { question: ReactNode; answer: ReactNode }[] }) {
  if (!items.length) return null;
  return (
    <section>
      <h2 id="quiz">{vi.quiz}</h2>
      {intro}
      <ol className="quiz">
        {items.map(({ question, answer }, i) => (
          <li key={i}>
            {question}
            <details>
              <summary><span className="closed">{vi.showAnswer}</span><span className="opened">{vi.hideAnswer}</span></summary>
              <div className="answer">{answer}</div>
            </details>
          </li>
        ))}
      </ol>
    </section>
  );
}
