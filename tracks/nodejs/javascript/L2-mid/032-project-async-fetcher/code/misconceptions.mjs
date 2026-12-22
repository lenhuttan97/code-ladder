import { setTimeout as wait } from 'node:timers/promises';

const results = [];
await Promise.all([
  wait(10, 'weather').then((value) => results.push(value)),
  wait(1, 'news').then((value) => results.push(value)),
]);
console.log('push in finishing order:', results);

let finished = false;
const slow = wait(20).then(() => {
  finished = true;
});
await Promise.race([slow, wait(1)]);
console.log('race returned, slow finished:', finished);
await slow;
console.log('but it was still running:', finished);
