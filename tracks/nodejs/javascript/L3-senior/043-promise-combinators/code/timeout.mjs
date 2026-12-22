import { work } from './fake.mjs';

for (const ms of [20, 500]) {
  try {
    console.log(await work(`report in ${ms}ms`, ms, { signal: AbortSignal.timeout(100) }));
  } catch (error) {
    console.log(`${error.name}: gave up on ${ms}ms`);
  }
}
