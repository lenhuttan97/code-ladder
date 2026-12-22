const FORBIDDEN = new Set(['__proto__', 'constructor', 'prototype']);

export function safeMerge(target, source) {
  for (const [key, value] of Object.entries(source)) {
    if (FORBIDDEN.has(key)) continue;
    const isPlain = typeof value === 'object' && value !== null && !Array.isArray(value);
    if (isPlain) target[key] = safeMerge(Object.hasOwn(target, key) ? target[key] : {}, value);
    else target[key] = value;
  }
  return target;
}

/** Better still: copy only the fields you know. */
export function pickSettings(body) {
  const settings = {};
  if (['light', 'dark'].includes(body.theme)) settings.theme = body.theme;
  if (Number.isInteger(body.fontSize)) settings.fontSize = body.fontSize;
  return settings;
}
