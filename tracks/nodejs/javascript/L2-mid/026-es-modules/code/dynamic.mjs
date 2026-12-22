const wantsPrices = true;

if (wantsPrices) {
  const { addTax } = await import('./price.mjs');
  console.log(addTax(500));
}
