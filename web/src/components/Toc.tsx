import { vi } from "../messages/vi";

export function Toc({ items }: { items: { id: string; text: string; sub?: boolean }[] }) {
  return (
    <nav className="toc" aria-label={vi.onThisPage}>
      <p>{vi.onThisPage}</p>
      <ul>{items.map(({ id, text, sub }) => <li key={id} className={sub ? "toc-sub" : undefined}><a href={`#${id}`}>{text}</a></li>)}</ul>
    </nav>
  );
}
