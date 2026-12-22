const internalId = Symbol('internalId');
const user = { name: 'Lan', [internalId]: 42 };

console.log(Object.keys(user), JSON.stringify(user));
console.log(user[internalId], Symbol('internalId') === internalId);
console.log(Object.getOwnPropertySymbols(user));

const money = {
  amount: 5,
  [Symbol.toPrimitive](hint) {
    return hint === 'number' ? this.amount : `${this.amount} USD`;
  },
};
console.log(`${money}`, +money);

const range = {
  *[Symbol.iterator]() {
    yield* [1, 2, 3];
  },
};
console.log([...range]);
