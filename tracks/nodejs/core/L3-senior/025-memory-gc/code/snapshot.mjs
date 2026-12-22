/** Count live objects by class name in a V8 heap snapshot. */
import { getHeapSnapshot } from 'node:v8';
import { json } from 'node:stream/consumers';

export async function countObjects() {
  const { snapshot, nodes, strings } = await json(getHeapSnapshot());
  const fields = snapshot.meta.node_fields;
  const types = snapshot.meta.node_types[0];
  const [type, name, size] = ['type', 'name', 'self_size'].map((field) => fields.indexOf(field));
  const counts = new Map();
  for (let i = 0; i < nodes.length; i += fields.length) {
    if (types[nodes[i + type]] !== 'object') continue;
    const key = strings[nodes[i + name]];
    const entry = counts.get(key) ?? { count: 0, bytes: 0 };
    entry.count += 1;
    entry.bytes += nodes[i + size];
    counts.set(key, entry);
  }
  return counts;
}

/** The classes whose number of live objects grew the most. */
export function growth(before, after, limit = 3) {
  return [...after]
    .map(([name, { count }]) => ({ name, grew: count - (before.get(name)?.count ?? 0) }))
    .sort((a, b) => b.grew - a.grew)
    .slice(0, limit);
}
