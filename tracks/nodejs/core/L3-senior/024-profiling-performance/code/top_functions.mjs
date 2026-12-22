/** Print the functions with the most own time from a .cpuprofile file. */
import { readFileSync } from 'node:fs';

export function topFunctions(profile, count = 3) {
  const own = new Map();
  const names = new Map(profile.nodes.map((node) => [node.id, node.callFrame.functionName || '(anonymous)']));
  profile.samples.forEach((id, i) => {
    own.set(names.get(id), (own.get(names.get(id)) ?? 0) + profile.timeDeltas[i]);
  });
  const total = profile.timeDeltas.reduce((sum, t) => sum + t, 0);
  return [...own]
    .sort((a, b) => b[1] - a[1])
    .slice(0, count)
    .map(([name, time]) => ({ name, percent: Math.round((time / total) * 100) }));
}

if (process.argv[2]) console.table(topFunctions(JSON.parse(readFileSync(process.argv[2], 'utf8')), 4));
