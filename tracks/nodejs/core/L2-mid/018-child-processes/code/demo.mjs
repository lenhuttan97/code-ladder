import { execFile, spawn } from 'node:child_process';
import { promisify } from 'node:util';

const { stdout } = await promisify(execFile)('git', ['--version']);
console.log('execFile:', stdout.startsWith('git version'));

const child = spawn(process.execPath, ['-e', 'for (let i = 1; i <= 3; i += 1) console.log(`line ${i}`)']);
for await (const chunk of child.stdout) {
  process.stdout.write(chunk);
}
console.log('exit code:', child.exitCode ?? (await new Promise((resolve) => child.on('close', resolve))));
