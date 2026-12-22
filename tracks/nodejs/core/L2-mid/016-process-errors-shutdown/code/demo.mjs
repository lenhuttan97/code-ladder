import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createInterface } from 'node:readline';
import { setTimeout as wait } from 'node:timers/promises';

async function scenario(label, path, signal) {
  const child = spawn(process.execPath, ['app.mjs']);
  const lines = [];
  const output = createInterface({ input: child.stdout });
  const [port] = await once(output, 'line');
  output.on('line', (line) => lines.push(line));

  const answer = fetch(`http://127.0.0.1:${port}${path}`).then((response) => response.text(), () => 'connection lost');
  await wait(50);
  if (signal) {
    child.kill(signal);
    await wait(30);
    lines.push(`(new request while stopping: ${await fetch(`http://127.0.0.1:${port}/`).then(() => 'accepted', () => 'refused')})`);
  }
  const [code] = await once(child, 'close');
  console.log(`== ${label}: exit code ${code}\n  request in progress: ${await answer}\n  ${lines.join('\n  ')}`);
}

for (const args of [
  ['SIGTERM during a request', '/', 'SIGTERM'],
  ['a request that never ends', '/stuck', 'SIGTERM'],
  ['a bug', '/crash'],
]) {
  await scenario(...args);
}
