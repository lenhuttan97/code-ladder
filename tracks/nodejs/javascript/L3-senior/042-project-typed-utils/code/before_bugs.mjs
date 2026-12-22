import { firstOr, pick, sortBy } from './before/utils.js';

const names = [{ name: 'Minh' }, { name: 'An' }];
console.log(sortBy(names, 'name').map((user) => user.name));
console.log(firstOr([0, 1], 99));
console.log(pick({ id: 1, name: 'Lan' }, ['naem']));
