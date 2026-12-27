import { CopyButton } from "./CopyButton";

// `html` is shiki's own output, which escapes the source code.
export function CodeBlock({ code, html, label }: { code: string; html: string; label: string }) {
  return (
    <figure className="code-block">
      <figcaption>
        <span>{label || "text"}</span>
        <CopyButton text={code} />
      </figcaption>
      <div dangerouslySetInnerHTML={{ __html: html }} />
    </figure>
  );
}
