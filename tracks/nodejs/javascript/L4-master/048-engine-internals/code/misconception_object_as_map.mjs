const counts = {};
for (const word of ['tea', 'constructor', 'tea']) counts[word] = (counts[word] ?? 0) + 1;
console.log(counts.tea, counts.constructor);

const safe = new Map();
for (const word of ['tea', 'constructor', 'tea']) safe.set(word, (safe.get(word) ?? 0) + 1);
console.log(safe.get('tea'), safe.get('constructor'));
