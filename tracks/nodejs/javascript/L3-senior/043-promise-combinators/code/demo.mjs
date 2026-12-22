import { work } from './fake.mjs';

const start = performance.now();
console.log('all:', await Promise.all([work('users', 100), work('orders', 50), work('prices', 80)]));
console.log('took about as long as the slowest:', performance.now() - start < 200);

const settled = await Promise.allSettled([work('users', 20), work('ads', 10, { fail: true })]);
for (const result of settled) {
  console.log('allSettled:', result.status, result.status === 'fulfilled' ? result.value : result.reason.message);
}

console.log('race:', await Promise.race([work('slow', 50), work('fast', 5)]));
console.log('any:', await Promise.any([work('mirror 1', 5, { fail: true }), work('mirror 2', 20)]));
