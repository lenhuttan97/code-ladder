// module: prints what this Node.js version supports, so the result differs between versions.
const parses = (code) => {
  try {
    new Function(code);
    return true;
  } catch {
    return false;
  }
};

export const checks = {
  'Set methods (2025)': () => typeof Set.prototype.union === 'function',
  'Promise.try (2025)': () => typeof Promise.try === 'function',
  'RegExp.escape (2025)': () => typeof RegExp.escape === 'function',
  'Array.fromAsync (2026)': () => typeof Array.fromAsync === 'function',
  'Map getOrInsert (2026)': () => typeof Map.prototype.getOrInsert === 'function',
  'using (2027)': () => parses('{ using file = null; }'),
  'Temporal (2027)': () => typeof globalThis.Temporal === 'object',
  'decorators (not finished)': () => parses('@log class A {}'),
};

export const report = () =>
  Object.entries(checks).map(([name, check]) => `${check() ? 'yes' : 'no '} ${name}`);

if (import.meta.main ?? process.argv[1] === import.meta.filename) {
  console.log(process.version);
  console.log(report().join('\n'));
}
