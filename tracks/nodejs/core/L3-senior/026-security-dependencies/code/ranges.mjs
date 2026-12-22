/** The highest version that a caret range accepts (versions 1.0.0 and up). */
export function bestMatch(range, published) {
  const parse = (version) => version.split('.').map(Number);
  const compare = (a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
  if (!range.startsWith('^')) return published.includes(range) ? range : undefined;
  const wanted = parse(range.slice(1));
  return published
    .filter((version) => parse(version)[0] === wanted[0] && compare(parse(version), wanted) >= 0)
    .sort((a, b) => compare(parse(a), parse(b)))
    .at(-1);
}

console.log('monday :', bestMatch('^1.2.0', ['1.2.0', '1.2.1']));
console.log('tuesday:', bestMatch('^1.2.0', ['1.2.0', '1.2.1', '1.3.0-is-not-parsed'.slice(0, 5), '2.0.0']));
console.log('exact  :', bestMatch('1.2.0', ['1.2.0', '1.2.1']));
