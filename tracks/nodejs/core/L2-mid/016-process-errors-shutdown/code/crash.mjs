import { spawnSync } from 'node:child_process';

function run(label, code) {
  const { status, stdout, stderr } = spawnSync(process.execPath, ['--input-type=module', '-e', code], { encoding: 'utf8' });
  const reason = stderr.split('\n').find((line) => /^\w*Error/.test(line)) ?? '';
  console.log(`${label}: exit code ${status} ${stdout.trim().replaceAll('\n', ' | ')} ${reason}`.trim());
}

run('normal end', "console.log('done')");
run('uncaught exception', "setTimeout(() => { throw new Error('boom'); }, 1); setTimeout(() => console.log('never'), 50)");
run('unhandled rejection', "Promise.reject(new Error('lost')); setTimeout(() => console.log('never'), 50)");
run('process.exitCode', "process.exitCode = 3; setTimeout(() => console.log('still finishes'), 5)");
run('process.exit', "setTimeout(() => console.log('never'), 5); process.exit(3)");
