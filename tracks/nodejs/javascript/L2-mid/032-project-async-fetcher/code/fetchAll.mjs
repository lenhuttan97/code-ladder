// module: used by demo.mjs and the tests
export class TimeoutError extends Error {
  name = 'TimeoutError';
}

/**
 * Load every source with a limit on concurrent calls.
 * Always resolves, with one { name, ok, value | error, attempts } per source, in input order.
 */
export async function fetchAll(sources, { limit = 3, timeout = 1000, retries = 1, onDone = () => {} } = {}) {
  const results = new Array(sources.length);
  let next = 0;

  async function worker() {
    while (next < sources.length) {
      const index = next;
      next += 1;
      results[index] = await fetchOne(sources[index], timeout, retries);
      onDone(results[index]);
    }
  }

  await Promise.all(Array.from({ length: Math.min(limit, sources.length) }, worker));
  return results;
}

async function fetchOne({ name, load }, timeout, retries) {
  for (let attempts = 1; ; attempts += 1) {
    const controller = new AbortController();
    try {
      const value = await withTimeout(load(controller.signal), timeout);
      return { name, ok: true, value, attempts };
    } catch (error) {
      controller.abort();
      if (attempts > retries) {
        return { name, ok: false, error, attempts };
      }
    }
  }
}

function withTimeout(promise, ms) {
  let timer;
  const expired = new Promise((resolve, reject) => {
    timer = setTimeout(() => reject(new TimeoutError(`no answer after ${ms} ms`)), ms);
  });
  return Promise.race([promise, expired]).finally(() => clearTimeout(timer));
}
