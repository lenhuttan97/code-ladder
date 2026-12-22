// module: a round-robin load balancer that skips servers which do not answer.
import { createServer, request as httpRequest } from 'node:http';

const forward = (port, incoming) =>
  new Promise((resolve, reject) => {
    const { url, method, headers } = incoming;
    httpRequest({ port, host: '127.0.0.1', path: url, method, headers, agent: false }, resolve)
      .on('error', reject)
      .end();
  });

export function createBalancer(ports) {
  let next = 0;
  const server = createServer(async (incoming, response) => {
    for (let attempt = 0; attempt < ports.length; attempt++) {
      const port = ports[next++ % ports.length];
      try {
        const answer = await forward(port, incoming);
        response.writeHead(answer.statusCode, answer.headers);
        answer.pipe(response);
        return;
      } catch {
        // This server is down; try the next one.
      }
    }
    response.writeHead(503).end();
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}
