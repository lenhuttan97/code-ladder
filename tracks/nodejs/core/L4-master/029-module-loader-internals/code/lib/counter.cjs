console.log('counter.cjs runs');
let count = 0;
exports.next = () => ++count;
