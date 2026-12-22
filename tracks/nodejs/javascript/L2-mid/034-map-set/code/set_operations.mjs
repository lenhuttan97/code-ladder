const frontEnd = new Set(['Lan', 'Minh']);
const backEnd = new Set(['Minh', 'Hoa']);

console.log('both:  ', [...frontEnd.intersection(backEnd)]);
console.log('any:   ', [...frontEnd.union(backEnd)]);
console.log('only 1:', [...frontEnd.difference(backEnd)]);
