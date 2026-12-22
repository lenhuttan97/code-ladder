import { pbkdf2, pbkdf2Sync } from 'node:crypto';
import { createServer } from 'node:http';

const HASH = ['secret', 'salt', 400_000, 64, 'sha512'];
const server = createServer((request, response) => {
  if (request.url === '/sync') {
    pbkdf2Sync(...HASH);
    response.end();
  } else if (request.url === '/async') {
    pbkdf2(...HASH, () => response.end());
  } else {
    response.end();
  }
});
await new Promise((resolve) => server.listen(0, resolve));
const get = (path) => fetch(`http://localhost:${server.address().port}${path}`).then((r) => r.text());

for (const slow of ['/sync', '/async']) {
  const finished = [];
  await Promise.all([slow, '/fast'].map((path) => get(path).then(() => finished.push(path))));
  console.log('finished in this order:', finished.join(', '));
}
server.close();
