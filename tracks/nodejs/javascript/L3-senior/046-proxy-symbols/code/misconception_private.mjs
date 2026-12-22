class Counter {
  #count = 0;
  add() { return ++this.#count; }
}

const plain = new Proxy(new Counter(), {});
try {
  plain.add();
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}

const bound = new Proxy(new Counter(), {
  get(target, key) {
    const value = Reflect.get(target, key, target);
    return typeof value === 'function' ? value.bind(target) : value;
  },
});
console.log(bound.add(), bound.add());
