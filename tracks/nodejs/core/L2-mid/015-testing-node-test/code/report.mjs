import { spawnSync } from 'node:child_process';

const { NODE_TEST_CONTEXT, ...env } = process.env;
const run = (...args) => spawnSync(process.execPath, ['--test', ...args], { env, encoding: 'utf8' }).stdout;

console.log(run('--test-reporter=spec', 'orders.test.mjs').replace(/ \([\d.]+ms\)/g, '').split('ℹ')[0].trim());

const coverage = run('--test-reporter=spec', '--experimental-test-coverage', '--test-coverage-include=orders.mjs', 'orders.test.mjs');
console.log(coverage.split('\n').find((line) => line.includes('orders.mjs')).trim());
