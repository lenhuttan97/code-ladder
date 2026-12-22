const load = (name) => new Promise((resolve) => setTimeout(() => resolve(name), 100));

async function timed(label, run) {
  const start = performance.now();
  const result = await run();
  console.log(label, result, `about ${Math.round((performance.now() - start) / 100) / 10}s`);
}

await timed('one by one:', async () => [await load('a'), await load('b'), await load('c')]);
await timed('together:  ', () => Promise.all([load('a'), load('b'), load('c')]));
await timed('from a list:', () => Promise.all(['a', 'b', 'c'].map((name) => load(name))));
