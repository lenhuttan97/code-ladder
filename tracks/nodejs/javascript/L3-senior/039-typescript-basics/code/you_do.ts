interface Task {
  title: string;
  done: boolean;
}

function countOpen(tasks: Task[]): number {
  return tasks.filter((task) => !task.done).length;
}

function average(numbers: number[]): number | undefined {
  if (numbers.length === 0) return undefined;
  return numbers.reduce((sum, n) => sum + n, 0) / numbers.length;
}

function repeat(text: string, times: number = 2): string {
  return Array.from({ length: times }, () => text).join(' ');
}

console.log(countOpen([{ title: 'a', done: true }, { title: 'b', done: false }]));
console.log(average([2, 4]), average([]));
console.log(repeat('hi'), '|', repeat('hi', 3));
