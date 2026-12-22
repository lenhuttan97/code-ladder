import assert from 'node:assert/strict';

try {
  assert.deepEqual({ name: 'Lan', score: 5 }, { name: 'Lan', score: 8 });
} catch (error) {
  console.log(error.message);
}
