console.log('decimals:', 0.1 + 0.2);

class LeakyAccount {
  constructor() {
    this.balance = 0;
    this.history = [];
  }
}
const leaky = new LeakyAccount();
leaky.balance = 1000000;
console.log('anyone can write:', leaky.balance, 'history:', leaky.history);

function depositFirst(from, to, amount) {
  to.balance += amount;
  if (from.balance < amount) {
    throw new Error('not enough money');
  }
  from.balance -= amount;
}
const a = { balance: 10 };
const b = { balance: 0 };
try {
  depositFirst(a, b, 50);
} catch (error) {
  console.log(error.message, a.balance, b.balance);
}
