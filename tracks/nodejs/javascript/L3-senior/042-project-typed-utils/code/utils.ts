/** Split a list into parts of at most `size` items. */
export function chunk<T>(items: readonly T[], size: number): T[][] {
  if (!Number.isInteger(size) || size < 1) throw new RangeError(`size must be a positive integer, got ${size}`);
  const result: T[][] = [];
  for (let i = 0; i < items.length; i += size) result.push(items.slice(i, i + size));
  return result;
}

/** Return a sorted copy. The original list is not changed. */
export function sortBy<T>(items: readonly T[], getValue: (item: T) => string | number): T[] {
  return [...items].sort((a, b) => compare(getValue(a), getValue(b)));
}

function compare(a: string | number, b: string | number): number {
  if (typeof a === 'number' && typeof b === 'number') return a - b;
  return String(a).localeCompare(String(b));
}

/** Copy only the listed properties. */
export function pick<T extends object, K extends keyof T>(object: T, keys: readonly K[]): Pick<T, K> {
  const result = {} as Pick<T, K>;
  for (const key of keys) result[key] = object[key];
  return result;
}

/** The first item, or `fallback` when the list is empty. */
export function firstOr<T>(items: readonly T[], fallback: T): T {
  const [first] = items;
  return items.length === 0 ? fallback : (first as T);
}
