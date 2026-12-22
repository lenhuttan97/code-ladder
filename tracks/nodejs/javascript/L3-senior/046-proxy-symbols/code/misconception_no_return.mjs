const user = new Proxy({}, {
  set(target, key, value) {
    target[key] = value;
  },
});
try {
  user.name = 'Lan';
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
