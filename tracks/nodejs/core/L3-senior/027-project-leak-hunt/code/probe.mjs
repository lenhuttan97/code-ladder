/** Measure live memory after rounds of the same work. Needs --expose-gc. */
export function probe(work, { rounds = 6, perRound = 300 } = {}) {
  const megabytes = [];
  for (let round = 0; round < rounds; round++) {
    for (let i = 0; i < perRound; i++) work(round * perRound + i);
    gc();
    megabytes.push(process.memoryUsage().heapUsed / 1024 / 1024);
  }
  return megabytes;
}

/** Growth per round, ignoring the first round, where caches fill up. */
export function slope(megabytes) {
  return (megabytes.at(-1) - megabytes[1]) / (megabytes.length - 2);
}

export const isLeaking = (megabytes, limit = 0.2) => slope(megabytes) > limit;
