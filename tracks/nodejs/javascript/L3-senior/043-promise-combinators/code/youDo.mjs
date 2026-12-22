/** Exercise 1: like Promise.all, but cancel the others when one fails. */
export async function allOrCancel(tasks) {
  const controller = new AbortController();
  try {
    return await Promise.all(tasks.map((task) => task(controller.signal)));
  } catch (error) {
    controller.abort(error);
    throw error;
  }
}

/** Exercise 2: run at most `limit` tasks at the same time, keep the order of the results. */
export async function mapLimit(items, limit, fn) {
  const results = new Array(items.length);
  let next = 0;
  async function worker() {
    while (next < items.length) {
      const index = next++;
      results[index] = await fn(items[index], index);
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker));
  return results;
}
