const parse = (text) => text.split(".").map(Number);

function compare(a, b) {
  for (let i = 0; i < 3; i++) {
    if (a[i] !== b[i]) return a[i] - b[i];
  }
  return 0;
}

function allows(range, version) {
  const symbol = range[0];
  const base = parse(range.slice(1));
  const wanted = parse(version);
  if (compare(wanted, base) < 0) return false;
  if (symbol === "^") return wanted[0] === base[0];
  return wanted[0] === base[0] && wanted[1] === base[1];
}

for (const version of ["1.4.1", "1.4.9", "1.10.0", "2.0.0"]) {
  console.log(version, allows("^1.4.2", version), allows("~1.4.2", version));
}
