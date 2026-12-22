import { work } from './fake.mjs';

const log = [];
const jobs = [
  work('users', 10),
  work('ads', 20, { fail: true }),
  work('orders', 40).then((name) => log.push(name)),
];
try {
  await Promise.all(jobs);
} catch (error) {
  console.log('caught:', error.message, '| orders done yet?', log.includes('orders'));
}
await new Promise((resolve) => setTimeout(resolve, 50));
console.log('nobody stopped it:', log);
