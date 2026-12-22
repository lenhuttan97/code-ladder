import { createRequire } from 'node:module';
import * as imported from 'tea';

const required = createRequire(import.meta.url)('tea');
console.log(imported.kind, required.kind, 'same module:', imported.kind === required.kind);
