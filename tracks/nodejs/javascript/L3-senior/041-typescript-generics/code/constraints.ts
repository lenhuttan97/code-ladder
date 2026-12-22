interface HasId {
  id: number;
}

function indexById<T extends HasId>(items: readonly T[]): Map<number, T> {
  return new Map(items.map((item) => [item.id, item]));
}

function pluck<T, K extends keyof T>(items: readonly T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

const users = [
  { id: 1, name: 'Lan', age: 20 },
  { id: 2, name: 'Minh', age: 25 },
];

console.log(indexById(users).get(2)?.name);
console.log(pluck(users, 'name'), pluck(users, 'age'));
