// module: solutions for the exercises
export function* zip(first, second) {
  const other = second[Symbol.iterator]();
  for (const value of first) {
    const { value: partner, done } = other.next();
    if (done) {
      return;
    }
    yield [value, partner];
  }
}

export function* walk(node) {
  yield node.name;
  for (const child of node.children ?? []) {
    yield* walk(child);
  }
}

export async function* pages(loadPage) {
  let cursor = 1;
  while (cursor !== null) {
    const { items, next } = await loadPage(cursor);
    yield* items;
    cursor = next;
  }
}
