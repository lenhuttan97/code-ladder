const map = new Map();
map.color = 'red';
console.log('property is not an entry:', map.size, map.get('color'));

map.set({ id: 1 }, 'Lan');
console.log('equal-looking object key:', map.get({ id: 1 }));

console.log('JSON of a map:', JSON.stringify(new Map([['a', 1]])));
console.log('via an object: ', JSON.stringify(Object.fromEntries(new Map([['a', 1]]))));

const points = new Set([[1, 2], [1, 2]]);
console.log('two equal arrays in a set:', points.size, '| as text:', new Set([[1, 2], [1, 2]].map(String)).size);
