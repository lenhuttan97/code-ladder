import { pbkdf2 } from 'node:crypto';

const jobs = Number(process.argv[2]);
const start = performance.now();
let left = jobs;
for (let i = 0; i < jobs; i++) {
  pbkdf2('secret', 'salt', 150_000, 64, 'sha512', () => {
    if (--left === 0) console.log(Math.round(performance.now() - start));
  });
}
