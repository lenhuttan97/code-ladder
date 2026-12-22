const { Account, CreditAccount, SavingsAccount, transfer } = require('./accounts.js');

function attempt(action) {
  try {
    action();
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
}

const lan = new Account('Lan', 500);
const minh = new CreditAccount('Minh', 300);
const hoa = new SavingsAccount('Hoa', 1200000, { yearlyRate: 6, isLocked: true });

transfer(lan, minh, 200);
minh.withdraw(450);
console.log(lan.balance, minh.balance);

attempt(() => lan.withdraw(301));
attempt(() => minh.withdraw(51));
attempt(() => hoa.withdraw(1));
attempt(() => lan.deposit(0.1));
attempt(() => transfer(lan, lan, 10));

console.log('interest:', hoa.addMonthlyInterest(), 'balance:', hoa.balance);
lan.history.push({ type: 'fake' });
console.log(lan.history);
