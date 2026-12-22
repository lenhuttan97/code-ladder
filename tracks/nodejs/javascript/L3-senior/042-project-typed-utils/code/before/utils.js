export function chunk(items, size) {
  const result = [];
  for (let i = 0; i < items.length; i += size) result.push(items.slice(i, i + size));
  return result;
}

export function sortBy(items, key) {
  return items.sort((a, b) => a[key] - b[key]);
}

export function pick(object, keys) {
  const result = {};
  for (const key of keys) result[key] = object[key];
  return result;
}

export function firstOr(items, fallback) {
  return items[0] || fallback;
}
