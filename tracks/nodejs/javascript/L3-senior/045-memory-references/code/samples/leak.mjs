const heap = () => { gc(); return process.memoryUsage().heapUsed / 1024 / 1024; };

function growth(handle) {
  const start = heap();
  for (let i = 0; i < 200_000; i++) handle({ id: i, body: 'x'.repeat(20) + i });
  return heap() - start;
}

const all = new Map();
const recent = new Map();
const byObject = new WeakMap();

console.log('Map that never forgets grows:', growth((request) => all.set(request.id, request)) > 10);
console.log('Map with a limit grows      :', growth((request) => {
  recent.set(request.id, request);
  if (recent.size > 100) recent.delete(recent.keys().next().value);
}) > 10);
console.log('WeakMap grows               :', growth((request) => byObject.set(request, 'seen')) > 10);
console.log(all.size, recent.size);
