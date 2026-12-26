import { vi } from "../messages/vi";

export function Toc({ items }: { items: { id: string; text: string }[] }) {
  return (
    <nav className="toc" aria-label={vi.onThisPage}>
      <p>{vi.onThisPage}</p>
      <ul>{items.map(({ id, text }) => <li key={id}><a href={`#${id}`}>{text}</a></li>)}</ul>
    </nav>
  );
}
