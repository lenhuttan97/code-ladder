import { count, increase } from './counter.mjs';
import * as again from './counter.mjs';

increase();
increase();
console.log(count, again.count);

try {
  count = 100;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
