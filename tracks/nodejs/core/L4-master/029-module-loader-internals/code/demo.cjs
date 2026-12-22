const { load } = require('./mini_require.cjs');

const first = load('./lib/counter', __dirname);
const second = load('./lib/counter.cjs', __dirname);
console.log('same object:', first === second, first.next(), second.next());
console.log('b saw a ready:', load('./lib/a', __dirname).whatBSaw);
console.log('real require agrees:', require('./lib/a.cjs').whatBSaw);
