import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
console.log('import: ', import.meta.resolve('tea'));
console.log('require:', require.resolve('tea'));
console.log('subpath:', import.meta.resolve('tea/menu'));
for (const request of ['tea/secret.mjs', './lib/counter']) {
  try {
    await import(request);
  } catch (error) {
    console.log(request, '->', error.code);
  }
}
