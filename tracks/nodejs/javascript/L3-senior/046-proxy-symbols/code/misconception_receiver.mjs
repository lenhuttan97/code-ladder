const base = { first: 'Lan', get label() { return `user ${this.first}`; } };
const without = new Proxy(base, { get: (target, key) => target[key] });
const withReceiver = new Proxy(base, { get: (target, key, receiver) => Reflect.get(target, key, receiver) });

console.log(Object.create(without, { first: { value: 'Minh' } }).label);
console.log(Object.create(withReceiver, { first: { value: 'Minh' } }).label);
