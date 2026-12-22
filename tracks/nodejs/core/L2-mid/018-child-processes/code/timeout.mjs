import { execFile, spawn } from 'node:child_process';
import { once } from 'node:events';
import { promisify } from 'node:util';

try {
  await promisify(execFile)('sleep', ['30'], { timeout: 50 });
} catch (error) {
  console.log('timeout: killed', error.killed, error.signal);
}

const child = spawn('sleep', ['30'], { signal: AbortSignal.timeout(50) });
const [error] = await once(child, 'error');
console.log('AbortSignal:', error.name);
