import looseAssert from 'node:assert';
import assert from 'node:assert/strict';

const outcome = (action) => {
  try {
    action();
    return 'passes';
  } catch (error) {
    return error.name;
  }
};

console.log("loose equal('8', 8):", outcome(() => looseAssert.equal('8', 8)));
console.log("strict equal('8', 8):", outcome(() => assert.equal('8', 8)));
console.log('equal on two arrays:', outcome(() => assert.equal([1], [1])));
console.log('deepEqual on two arrays:', outcome(() => assert.deepEqual([1], [1])));

const total = 0.1 + 0.2;
console.log('equal(0.1 + 0.2, 0.3):', outcome(() => assert.equal(total, 0.3)));
console.log('within a tolerance:', outcome(() => assert.ok(Math.abs(total - 0.3) < 1e-9)));
