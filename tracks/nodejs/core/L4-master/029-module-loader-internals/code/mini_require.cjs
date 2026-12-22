// module: how a CommonJS loader works, in about 30 lines.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const cache = new Map();

function resolve(request, fromFolder) {
  const base = path.resolve(fromFolder, request);
  for (const candidate of [base, `${base}.cjs`, `${base}.json`, path.join(base, 'index.cjs')]) {
    if (fs.statSync(candidate, { throwIfNoEntry: false })?.isFile()) return candidate;
  }
  throw new Error(`Cannot find module '${request}'`);
}

function load(request, fromFolder) {
  const filename = resolve(request, fromFolder);
  if (cache.has(filename)) return cache.get(filename).exports;

  const module = { exports: {} };
  cache.set(filename, module);
  const source = fs.readFileSync(filename, 'utf8');
  if (filename.endsWith('.json')) {
    module.exports = JSON.parse(source);
  } else {
    const folder = path.dirname(filename);
    const wrapper = vm.runInThisContext(
      `(function (exports, require, module, __filename, __dirname) {${source}\n})`, { filename });
    wrapper(module.exports, (next) => load(next, folder), module, filename, folder);
  }
  return module.exports;
}

module.exports = { load };
