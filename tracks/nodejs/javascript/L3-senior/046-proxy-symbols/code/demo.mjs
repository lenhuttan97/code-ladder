const settings = new Proxy({ theme: 'light' }, {
  get(target, key, receiver) {
    if (typeof key === 'string' && !Reflect.has(target, key)) {
      throw new ReferenceError(`unknown setting: ${key}`);
    }
    return Reflect.get(target, key, receiver);
  },
  set(target, key, value, receiver) {
    console.log(`${String(key)}: ${target[key]} -> ${value}`);
    return Reflect.set(target, key, value, receiver);
  },
});

settings.theme = 'dark';
console.log(settings.theme);
try {
  settings.tehme;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
