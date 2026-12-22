// Pure core: the time comes in as an argument, the decision comes out as a value.
export function reminders(tasks, now) {
  return tasks
    .filter((task) => !task.done && task.due <= now)
    .map((task) => `Overdue: ${task.title}`);
}

// Shell: the only place that reads the clock and prints.
function main() {
  const tasks = [{ title: 'pay rent', due: 0, done: false }];
  for (const line of reminders(tasks, Date.now())) console.log(line);
}

main();
