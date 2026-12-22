/** Finish after `ms`, with a value or an error. Stop early when the signal aborts. */
export function work(name, ms, { fail = false, signal } = {}) {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      signal?.removeEventListener('abort', stop);
      if (fail) reject(new Error(`${name} failed`));
      else resolve(name);
    }, ms);
    function stop() {
      clearTimeout(timer);
      reject(signal.reason);
    }
    if (signal?.aborted) stop();
    else signal?.addEventListener('abort', stop, { once: true });
  });
}
