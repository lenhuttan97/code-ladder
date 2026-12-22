import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createInterface } from 'node:readline';

const child = spawn(process.execPath, ['samples/main.mjs']);
const lines = createInterface({ input: child.stdout });
const [first] = await once(lines, 'line');
const base = `http://localhost:${first.split(' ')[1]}`;
lines.on('line', (line) => console.log('server:', line));

const slow = fetch(`${base}/slow`).then((r) => r.status);
await new Promise((resolve) => setTimeout(resolve, 50));
child.kill('SIGTERM');
await new Promise((resolve) => setTimeout(resolve, 20));
console.log('readyz during shutdown:', (await fetch(`${base}/readyz`)).status);
console.log('slow request still answered:', await slow);
const [code] = await once(child, 'exit');
console.log('exit code:', code);
