// module: solutions for the exercises
export function repeat(times, delay, onTick, onDone) {
  let count = 0;
  const timer = setInterval(() => {
    count += 1;
    onTick(count);
    if (count === times) {
      clearInterval(timer);
      onDone();
    }
  }, delay);
}

export function runAll(tasks, callback) {
  const results = [];
  let remaining = tasks.length;
  let failed = false;
  if (remaining === 0) {
    queueMicrotask(() => callback(null, results));
    return;
  }
  tasks.forEach((task, index) => {
    task((error, value) => {
      if (failed) {
        return;
      }
      if (error) {
        failed = true;
        callback(error);
        return;
      }
      results[index] = value;
      remaining -= 1;
      if (remaining === 0) {
        callback(null, results);
      }
    });
  });
}
