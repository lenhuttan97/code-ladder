const paid = new Set(['Lan', 'Minh', 'Hoa']);
const shipped = new Set(['Minh', 'An']);

console.log('paid, not shipped:', [...paid.difference(shipped)]);
console.log('both:', [...paid.intersection(shipped)]);
console.log('everyone:', paid.union(shipped).size);
