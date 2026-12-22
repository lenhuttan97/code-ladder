// module: the buggy server, started by the reader or by inspect.mjs
import { createServer } from 'node:http';

const cart = [
  { name: 'trà', price: 30000, quantity: 2 },
  { name: 'bánh', price: 45000, quantity: '1' },
];

export function total(items, shipping) {
  let sum = shipping;
  for (const item of items) {
    sum += item.price * item.quantity;
  }
  return sum;
}

const server = createServer((request, response) => {
  const url = new URL(request.url, 'http://localhost');
  const shipping = url.searchParams.get('shipping') ?? 0;
  const result = total(cart, shipping);
  response.end(JSON.stringify({ total: result }));
});

server.listen(Number(process.env.PORT ?? 3000), () => {
  console.log(`listening on ${server.address().port}`);
});
