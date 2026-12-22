// module: solutions for the exercises
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

export async function retry(task, { times = 3, delay = 10 } = {}) {
  for (let attempt = 1; ; attempt += 1) {
    try {
      return await task();
    } catch (error) {
      if (attempt >= times) {
        throw error;
      }
      await wait(delay * 2 ** (attempt - 1));
    }
  }
}

export async function mapInOrder(items, fn) {
  const results = [];
  for (const item of items) {
    results.push(await fn(item));
  }
  return results;
}

export async function mapWithLimit(items, limit, fn) {
  const results = new Array(items.length);
  let next = 0;
  async function worker() {
    while (next < items.length) {
      const index = next;
      next += 1;
      results[index] = await fn(items[index]);
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker));
  return results;
}
