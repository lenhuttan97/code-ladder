// module: one shop server. `cartStore` decides where carts live.
import { createServer } from 'node:http';

export function createShop(name, cartStore) {
  const server = createServer(async (request, response) => {
    const url = new URL(request.url, 'http://shop');
    const user = url.searchParams.get('user');
    if (url.pathname === '/add') await cartStore.add(user, url.searchParams.get('item'));
    response.setHeader('content-type', 'application/json');
    response.end(JSON.stringify({ servedBy: name, cart: await cartStore.get(user) }));
  });
  return new Promise((resolve) => server.listen(0, '127.0.0.1', () => resolve(server)));
}

export class MemoryCarts {
  #carts = new Map();

  async add(user, item) {
    this.#carts.set(user, [...(await this.get(user)), item]);
  }

  async get(user) {
    return this.#carts.get(user) ?? [];
  }
}
