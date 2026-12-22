function formatPrice(product) {
  return product.price.toFixed(0);
}

function buildLabel(product) {
  return `${product.name}: ${formatPrice(product)}`;
}

function main() {
  return buildLabel({ name: 'Trà', prcie: 30000 });
}

try {
  main();
} catch (error) {
  const lines = error.stack.split('\n').slice(0, 4);
  console.log(lines.map((line) => line.replace(/\(.*\/(.*)\)/, '($1)')).join('\n'));
}
