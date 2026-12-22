const assert = require('node:assert/strict');
const { Account, CreditAccount, SavingsAccount, transfer } = require('./accounts.js');

const account = new Account('Lan', 100);
for (const bad of [0, -5, 1.5, NaN, Infinity, '10']) {
  assert.throws(() => account.deposit(bad), RangeError);
}
assert.throws(() => account.withdraw(101), /not enough money/);
assert.equal(account.balance, 100);
assert.equal(account.history.length, 1);

const other = new Account('Minh');
assert.throws(() => transfer(account, other, 500));
assert.deepEqual([account.balance, other.balance], [100, 0]);
transfer(account, other, 100);
assert.deepEqual([account.balance, other.balance], [0, 100]);

const credit = new CreditAccount('Hoa', 50);
credit.withdraw(50);
assert.throws(() => credit.withdraw(1));

const savings = new SavingsAccount('An', 1000, { yearlyRate: 12 });
assert.equal(savings.addMonthlyInterest(), 10);
savings.withdraw(1010);
assert.equal(savings.addMonthlyInterest(), 0);

console.log('all checks passed');
