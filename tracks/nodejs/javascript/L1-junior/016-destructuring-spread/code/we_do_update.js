function finish(tasks, id) {
  return tasks.map((task) => (task.id === id ? { ...task, done: true } : task));
}

function addTask(tasks, title) {
  return [...tasks, { id: tasks.length + 1, title, done: false }];
}

const tasks = [{ id: 1, title: "Học", done: false }];
const updated = finish(addTask(tasks, "Chơi"), 1);
console.log(updated);
console.log("Gốc:", tasks.length, tasks[0].done);
