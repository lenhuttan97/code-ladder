const stock = new Map([
  ['trà', 5],
  ['bánh', 2],
]);

stock.set('sữa', 8);
stock.set('trà', stock.get('trà') - 1);

console.log(stock.get('trà'), stock.get('kẹo'), stock.has('kẹo'), stock.size);
for (const [name, quantity] of stock) {
  console.log(`${name}: ${quantity}`);
}

const visitors = new Set(['Lan', 'Minh', 'Lan']);
visitors.add('Hoa');
console.log(visitors.size, visitors.has('Minh'), [...visitors]);
