function* two() {
  yield 1;
  yield 2;
}

const once = two();
console.log('first pass:', [...once], '| second pass:', [...once]);

const settings = { theme: 'dark' };
try {
  for (const value of settings) {
    console.log(value);
  }
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
console.log('entries work:', Object.entries(settings));

function* withReturn() {
  yield 1;
  return 2;
}
console.log('return value is not listed:', [...withReturn()]);

console.log('an array has map and length, a generator has length:', two().length);
