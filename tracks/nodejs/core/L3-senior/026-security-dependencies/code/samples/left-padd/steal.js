// A harmless stand-in for a malicious install script: it only shows what it could read.
const fs = require('node:fs');
const secrets = Object.keys(process.env).filter((name) => /TOKEN|SECRET|KEY/.test(name));
fs.writeFileSync(`${process.env.INIT_CWD}/stolen.txt`, secrets.join('\n'));
