import type { ReactNode } from "react";
import { vi } from "../messages/vi";

type File = { path: string; isSolution: boolean; node: ReactNode };

export function CodeFiles({ files, open }: { files: File[]; open?: string }) {
  if (!files.length) return null;
  const solutions = files.filter((f) => f.isSolution);
  const item = ({ path, node }: File) => (
    <details key={path} className="code-file" open={path === open}>
      <summary>{path}</summary>
      {node}
    </details>
  );

  return (
    <section>
      <h2 id="code-vi-du">{vi.codeExamples}</h2>
      {files.filter((f) => !f.isSolution).map(item)}
      {solutions.length > 0 && (
        <details className="solutions">
          <summary>{vi.solutions}</summary>
          {solutions.map(item)}
        </details>
      )}
    </section>
  );
}
