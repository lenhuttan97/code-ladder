import { createRequire } from 'node:module';
import { count, increase } from './lib/live.mjs';

increase();
console.log('ESM sees the change:', count);

const { total, add } = createRequire(import.meta.url)('./lib/copied.cjs');
add();
console.log('destructured CJS value:', total);
