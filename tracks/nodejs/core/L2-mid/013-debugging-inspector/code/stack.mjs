async function readPrice(product) {
  await null;
  return product.price.amount;
}

async function buildInvoice(products) {
  const prices = [];
  for (const product of products) {
    prices.push(await readPrice(product));
  }
  return prices;
}

try {
  await buildInvoice([{ price: { amount: 5 } }, {}]);
} catch (error) {
  console.log(error.stack.split('\n').map((line) => line.replace(/file:\/\/.*\//, '')).join('\n'));
}
