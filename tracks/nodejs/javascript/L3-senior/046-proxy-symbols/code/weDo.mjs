export function validated(target, rules) {
  return new Proxy(target, {
    set(object, key, value, receiver) {
      const rule = rules[key];
      if (rule && !rule(value)) throw new TypeError(`invalid ${String(key)}: ${value}`);
      return Reflect.set(object, key, value, receiver);
    },
  });
}

const user = validated({ name: 'Lan', age: 20 }, {
  age: (value) => Number.isInteger(value) && value >= 0,
});
user.age = 21;
try {
  user.age = -1;
} catch (error) {
  console.log(error.message, '| still', user.age);
}
