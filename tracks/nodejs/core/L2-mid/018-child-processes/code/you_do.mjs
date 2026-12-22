// module: solutions for the exercises
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';

export async function* linesOf(command, args) {
  const child = spawn(command, args, { stdio: ['ignore', 'pipe', 'inherit'] });
  const exit = new Promise((resolve, reject) => {
    child.on('error', reject);
    child.on('close', resolve);
  });
  exit.catch(() => {});
  try {
    yield* createInterface({ input: child.stdout });
    const code = await exit;
    if (code !== 0) {
      throw new Error(`${command} exited with code ${code}`);
    }
  } finally {
    child.kill();
  }
}

export async function runAll(commands, limit) {
  const results = new Array(commands.length);
  let next = 0;
  async function worker() {
    while (next < commands.length) {
      const index = next;
      next += 1;
      const [command, ...args] = commands[index];
      results[index] = await new Promise((resolve) => {
        const child = spawn(command, args, { stdio: 'ignore' });
        child.on('error', (error) => resolve(error.code));
        child.on('close', (code) => resolve(code));
      });
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, commands.length) }, worker));
  return results;
}
