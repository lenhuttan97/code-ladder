import { createLeakyApp } from '../app.mjs';
import { createApp } from '../fixed_app.mjs';
import { isLeaking, probe } from '../probe.mjs';

const url = (i) => `/report/${i % 20}?visit=${i}`;
for (const [name, create] of [['leaky', createLeakyApp], ['fixed', createApp]]) {
  const app = create();
  const memory = probe((i) => app.handle(url(i)));
  if (process.argv[2] === '--numbers') console.log(name, memory.map((m) => m.toFixed(1)).join(' '));
  else console.log(`${name}: leaking? ${isLeaking(memory)}, listeners: ${app.prices.listenerCount('change')}`);
}
