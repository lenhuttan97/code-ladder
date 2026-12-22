// module: a server that uses setUpShutdown
import { createServer } from 'node:http';
import { setTimeout as wait } from 'node:timers/promises';
import { setUpShutdown } from './shutdown.mjs';

const server = createServer(async (request, response) => {
  if (request.url === '/crash') {
    setTimeout(() => { throw new Error('bug'); }, 1);
  }
  await wait(request.url === '/stuck' ? 60_000 : 150);
  response.end('order saved');
});

const heartbeat = setInterval(() => {}, 1000);
setUpShutdown({
  server,
  timeout: 400,
  cleanUp: async () => {
    clearInterval(heartbeat);
    console.log('database closed');
  },
});
server.listen(0, '127.0.0.1', () => console.log(server.address().port));
