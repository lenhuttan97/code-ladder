import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { createInterface } from 'node:readline';

const child = spawn(process.execPath, ['--inspect=127.0.0.1:0', 'server.mjs'], { env: { ...process.env, PORT: '0' } });
const [debuggerLine] = await once(createInterface({ input: child.stderr }), 'line');
const [serverLine] = await once(createInterface({ input: child.stdout }), 'line');
const port = serverLine.split(' ').at(-1);
const socket = new WebSocket(debuggerLine.replace('Debugger listening on ', ''));
await once(socket, 'open');

let lastId = 0;
const waiting = new Map();
const events = new EventTarget();
socket.onmessage = ({ data }) => {
  const message = JSON.parse(data);
  if (message.id) {
    waiting.get(message.id)(message.result);
  } else {
    events.dispatchEvent(new CustomEvent(message.method, { detail: message.params }));
  }
};
const send = (method, params = {}) =>
  new Promise((resolve) => {
    lastId += 1;
    waiting.set(lastId, resolve);
    socket.send(JSON.stringify({ id: lastId, method, params }));
  });

await send('Debugger.enable');
await send('Debugger.setBreakpointByUrl', { lineNumber: 11, urlRegex: 'server\\.mjs$' });

const paused = once(events, 'Debugger.paused');
const answer = fetch(`http://127.0.0.1:${port}/?shipping=15000`).then((response) => response.json());
const [{ detail }] = await paused;
const frame = detail.callFrames[0];
console.log('paused in', frame.functionName, 'at line', frame.location.lineNumber + 1);
for (const expression of ['sum', 'typeof sum', 'typeof shipping', 'item.name']) {
  const { result } = await send('Debugger.evaluateOnCallFrame', { callFrameId: frame.callFrameId, expression });
  console.log(`  ${expression} =`, result.value);
}
await send('Debugger.disable');
console.log('answer:', await answer);
socket.close();
child.kill();
