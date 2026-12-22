import { setTimeout as wait } from 'node:timers/promises';
import { fetchAll } from './fetchAll.mjs';

let newsCalls = 0;
const sources = [
  { name: 'weather', load: (signal) => wait(60, '28°C', { signal }) },
  {
    name: 'news',
    load: async () => {
      newsCalls += 1;
      if (newsCalls === 1) throw new Error('connection reset');
      return '3 tin mới';
    },
  },
  { name: 'stocks', load: (signal) => wait(5000, 'never', { signal }) },
  { name: 'quote', load: (signal) => wait(5, 'Học mỗi ngày', { signal }) },
];

const results = await fetchAll(sources, {
  limit: 4,
  timeout: 100,
  onDone: ({ name }) => console.log('done:', name),
});

console.log('---');
for (const { name, ok, value, error, attempts } of results) {
  console.log(`${name}: ${ok ? value : `lỗi (${error.name})`}, ${attempts} lần gọi`);
}
