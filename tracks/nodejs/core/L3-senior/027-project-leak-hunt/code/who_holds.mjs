import { json } from 'node:stream/consumers';
import { getHeapSnapshot } from 'node:v8';

import { createLeakyApp } from './app.mjs';

/** Count what points at the objects of one class: "<kind> <edge name>". */
async function holders(className) {
  const { snapshot, nodes, edges, strings } = await json(getHeapSnapshot());
  const { node_fields: nf, node_types: nt, edge_fields: ef, edge_types: et } = snapshot.meta;
  const at = (i, field) => nodes[i + nf.indexOf(field)];
  const counts = new Map();
  let edge = 0;
  for (let i = 0; i < nodes.length; i += nf.length) {
    for (let e = 0; e < at(i, 'edge_count'); e++, edge += ef.length) {
      const target = edges[edge + ef.indexOf('to_node')];
      if (strings[at(target, 'name')] !== className || nt[0][at(target, 'type')] !== 'object') continue;
      const kind = et[0][edges[edge + ef.indexOf('type')]];
      if (kind === 'weak') continue;
      const holder = `${nt[0][at(i, 'type')]} ${strings[at(i, 'name')]}`;
      counts.set(holder, (counts.get(holder) ?? 0) + 1);
    }
  }
  return [...counts].filter(([, count]) => count >= 100).map(([name]) => name).sort();
}

const app = createLeakyApp();
for (let i = 0; i < 100; i++) app.handle(`/report?visit=${i}`);
console.log(await holders('Report'));
