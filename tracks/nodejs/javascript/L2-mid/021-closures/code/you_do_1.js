function once(fn) {
  let called = false;
  let result;
  return (...args) => {
    if (!called) {
      called = true;
      result = fn(...args);
    }
    return result;
  };
}

const connect = once((host) => {
  console.log('connecting to', host);
  return `connection:${host}`;
});

console.log(connect('db'));
console.log(connect('other'));
