import { auditLock } from './auditLock.mjs';

console.log(auditLock({
  packages: {
    '': { name: 'app' },
    'node_modules/ok': { resolved: 'https://registry.npmjs.org/ok/-/ok-1.0.0.tgz', integrity: 'sha512-x' },
    'node_modules/native': { resolved: 'https://registry.npmjs.org/native/-/native-2.0.0.tgz', integrity: 'sha512-y', hasInstallScript: true },
    'node_modules/ok/node_modules/odd': { resolved: 'http://files.example.com/odd.tgz' },
  },
}));
