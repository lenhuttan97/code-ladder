import { exec, execFile } from 'node:child_process';
import { promisify } from 'node:util';

const fileName = 'menu.txt; echo HACKED';

const shell = await promisify(exec)(`echo reading ${fileName}`);
console.log('exec:    ', JSON.stringify(shell.stdout));

const direct = await promisify(execFile)('echo', ['reading', fileName]);
console.log('execFile:', JSON.stringify(direct.stdout));
