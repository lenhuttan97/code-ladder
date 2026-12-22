import { MemoryCarts, createShop } from './app.mjs';
import { createBalancer } from './balancer.mjs';

async function visit(label, stores) {
  const shops = await Promise.all(stores.map((store, index) => createShop(`shop-${index + 1}`, store)));
  const balancer = await createBalancer(shops.map((shop) => shop.address().port));
  const call = async (path) => {
    const response = await fetch(`http://127.0.0.1:${balancer.address().port}${path}`);
    return response.ok ? response.json() : response.status;
  };

  console.log(label);
  console.log('  add tea ', await call('/add?user=lan&item=tea'));
  console.log('  add milk', await call('/add?user=lan&item=milk'));
  console.log('  look    ', await call('/cart?user=lan'));

  shops[0].close();
  shops[0].closeAllConnections();
  console.log('  shop-1 is down:', await call('/cart?user=lan'));
  for (const server of [balancer, ...shops]) {
    server.close();
    server.closeAllConnections();
  }
}

await visit('each server keeps its own carts', [new MemoryCarts(), new MemoryCarts()]);
const shared = new MemoryCarts();
await visit('carts live in one shared store', [shared, shared]);
