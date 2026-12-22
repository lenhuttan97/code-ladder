console.log('no anchors:', /\d{4}/.test('abc12345'), /^\d{4}$/.test('abc12345'));

const digits = /\d/g;
console.log('test with g remembers:', digits.test('a1'), digits.test('a1'));

console.log('greedy:', '<b>một</b><b>hai</b>'.match(/<b>.*<\/b>/)[0], '| lazy:', '<b>một</b><b>hai</b>'.match(/<b>.*?<\/b>/)[0]);

console.log('\\w and Vietnamese:', 'tiếng'.match(/\w+/)[0], '| \\p{L}:', 'tiếng'.match(/\p{L}+/u)[0]);

console.log('replace without g:', 'a-b-c'.replace(/-/, '+'), '| with g:', 'a-b-c'.replace(/-/g, '+'));

try {
  'no digits'.match(/\d+/)[0];
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
