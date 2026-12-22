import { spawn } from 'node:child_process';
import { text } from 'node:stream/consumers';

function run(command, args, input = '') {
  const child = spawn(command, args);
  const exit = new Promise((resolve, reject) => {
    child.on('error', reject);
    child.on('close', (code, signal) => resolve({ code, signal }));
  });
  child.stdin.on('error', () => {});
  child.stdin.end(input);
  return Promise.all([exit, text(child.stdout), text(child.stderr)])
    .then(([status, stdout, stderr]) => ({ ...status, stdout, stderr }));
}

console.log((await run('sort', ['-n'], '10\n9\n100\n')).stdout.trim().split('\n'));

const failed = await run('ls', ['/khong-co']);
console.log('code', failed.code, '| stderr has text:', failed.stderr.length > 0);

await run('lenh-khong-co', []).catch((error) => console.log(error.code, error.path));
