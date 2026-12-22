import { chunk, pick, sortBy } from '../utils.ts';

const user = { id: 1, name: 'Lan' };
pick(user, ['naem']);
sortBy([user], 'name');
chunk('abc', 2);
