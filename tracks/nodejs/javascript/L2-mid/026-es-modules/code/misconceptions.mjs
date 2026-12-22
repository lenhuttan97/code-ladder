import { execFileSync } from 'node:child_process';
import { writeFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const folder = mkdtempSync(join(tmpdir(), 'modules-'));

function run(label, files) {
  for (const [name, code] of Object.entries(files)) {
    writeFileSync(join(folder, name), code);
  }
  try {
    execFileSync('node', [join(folder, 'main.mjs')], { stdio: 'pipe' });
    console.log(`${label}: no error`);
  } catch (error) {
    const line = String(error.stderr).split('\n').find((text) => /^\w*Error/.test(text));
    console.log(`${label}\n  ${line.replaceAll(folder, '')}`);
  }
}

run('braces around a default export', {
  'cart.mjs': 'export default class Cart {}',
  'main.mjs': "import { Cart } from './cart.mjs';",
});
run('no extension', { 'main.mjs': "import './cart';" });
run('no ./', { 'main.mjs': "import 'cart.mjs';" });
run('require in a module', { 'main.mjs': "require('./cart.mjs');" });
run('import inside if', { 'main.mjs': "if (true) { import './cart.mjs'; }" });

rmSync(folder, { recursive: true });
