import { createServer } from 'node:http';

/** `checks` maps a dependency name to an async function that throws when it is down. */
export function createApp({ checks = {}, log = console.log } = {}) {
  let shuttingDown = false;

  async function ready() {
    if (shuttingDown) return { ok: false, reason: 'shutting down' };
    for (const [name, check] of Object.entries(checks)) {
      try {
        await check();
      } catch {
        return { ok: false, reason: name };
      }
    }
    return { ok: true };
  }

  const server = createServer(async (request, response) => {
    const send = (status, body) => {
      response.writeHead(status, { 'content-type': 'application/json' });
      response.end(JSON.stringify(body));
    };
    if (request.url === '/livez') return send(200, { ok: true });
    if (request.url === '/readyz') {
      const state = await ready();
      return send(state.ok ? 200 : 503, state);
    }
    if (request.url === '/slow') await new Promise((resolve) => setTimeout(resolve, 200));
    return send(200, { hello: 'world' });
  });

  /** Stop taking traffic, finish the running requests, then give up after `timeoutMs`. */
  async function shutdown({ drainMs = 0, timeoutMs = 5000 } = {}) {
    if (shuttingDown) return;
    shuttingDown = true;
    log('not ready any more');
    await new Promise((resolve) => setTimeout(resolve, drainMs));
    const force = setTimeout(() => server.closeAllConnections(), timeoutMs);
    await new Promise((resolve) => {
      server.close(resolve);
      server.closeIdleConnections();
    });
    clearTimeout(force);
    log('all requests finished');
  }

  return { server, shutdown };
}
