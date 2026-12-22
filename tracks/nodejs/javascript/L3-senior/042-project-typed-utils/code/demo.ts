import { chunk, firstOr, pick, sortBy } from './utils.ts';

const users = [
  { id: 1, name: 'Minh', password: 'x' },
  { id: 2, name: 'An', password: 'y' },
];

console.log(sortBy(users, (user) => user.name).map((user) => user.name));
console.log(users.map((user) => pick(user, ['id', 'name'])));
console.log(firstOr([0, 1], 99), firstOr([], 99));
console.log(chunk([1, 2, 3], 2));
