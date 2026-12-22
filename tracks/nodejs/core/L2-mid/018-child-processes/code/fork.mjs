import { fork } from 'node:child_process';
import { once } from 'node:events';

const child = fork('fork_child.mjs');
child.send({ from: 1, to: 1_000_000 });
const [message] = await once(child, 'message');
console.log(message);
