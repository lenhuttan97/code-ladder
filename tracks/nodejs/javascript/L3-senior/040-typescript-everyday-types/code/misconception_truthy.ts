function showStock(quantity: number | undefined): string {
  if (!quantity) return 'unknown';
  return `${quantity} left`;
}

function showStockFixed(quantity: number | undefined): string {
  if (quantity === undefined) return 'unknown';
  return `${quantity} left`;
}

console.log(showStock(0), '|', showStockFixed(0));
