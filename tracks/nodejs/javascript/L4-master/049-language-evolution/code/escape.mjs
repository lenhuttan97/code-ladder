export function escapeRegExp(text) {
  if (typeof RegExp.escape === 'function') return RegExp.escape(text);
  return text.replace(/[\\^$.*+?()[\]{}|\-/]/g, '\\$&');
}

const search = 'a.b';
const files = ['a.b', 'axb'];
console.log('raw pattern:', files.filter((name) => new RegExp(`^${search}$`).test(name)));
console.log('escaped:    ', files.filter((name) => new RegExp(`^${escapeRegExp(search)}$`).test(name)));
