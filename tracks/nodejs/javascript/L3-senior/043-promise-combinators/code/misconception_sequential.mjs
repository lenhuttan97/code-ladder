import { work } from './fake.mjs';

async function timed(action) {
  const start = performance.now();
  await action();
  return performance.now() - start;
}

const names = ['a', 'b', 'c', 'd'];
const oneByOne = await timed(async () => {
  for (const name of names) await work(name, 40);
});
const together = await timed(() => Promise.all(names.map((name) => work(name, 40))));
console.log('loop waits for each:', oneByOne > 150, '| together:', together < 100);
