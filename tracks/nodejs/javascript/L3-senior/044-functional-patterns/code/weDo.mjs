export function moveTask(board, taskId, status) {
  return {
    ...board,
    tasks: board.tasks.map((task) => (task.id === taskId ? { ...task, status } : task)),
  };
}

const board = { name: 'Home', tasks: [{ id: 1, status: 'todo' }, { id: 2, status: 'todo' }] };
const next = moveTask(board, 1, 'done');
console.log(next.tasks.map((task) => task.status), board.tasks[0].status);
console.log('untouched task is shared:', next.tasks[1] === board.tasks[1]);
