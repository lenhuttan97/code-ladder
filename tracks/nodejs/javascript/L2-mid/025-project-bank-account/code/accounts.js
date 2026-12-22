class Account {
  #balance = 0;
  #history = [];

  constructor(owner, initialBalance = 0) {
    this.owner = owner;
    if (initialBalance !== 0) {
      this.deposit(initialBalance);
    }
  }

  get balance() {
    return this.#balance;
  }

  get history() {
    return this.#history.map((entry) => ({ ...entry }));
  }

  /** The lowest balance this account may reach. */
  get limit() {
    return 0;
  }

  canWithdraw(amount) {
    return this.#balance - amount >= this.limit;
  }

  deposit(amount) {
    Account.#checkAmount(amount);
    this.#record('deposit', amount);
  }

  withdraw(amount) {
    Account.#checkAmount(amount);
    if (!this.canWithdraw(amount)) {
      throw new Error(`${this.owner}: not enough money for ${amount}`);
    }
    this.#record('withdraw', -amount);
  }

  #record(type, change) {
    this.#balance += change;
    this.#history.push({ type, change, balance: this.#balance });
  }

  static #checkAmount(amount) {
    if (!Number.isSafeInteger(amount) || amount <= 0) {
      throw new RangeError(`amount must be a positive whole number, got ${amount}`);
    }
  }
}

class CreditAccount extends Account {
  #creditLimit;

  constructor(owner, creditLimit) {
    super(owner);
    this.#creditLimit = creditLimit;
  }

  get limit() {
    return -this.#creditLimit;
  }
}

class SavingsAccount extends Account {
  constructor(owner, initialBalance, { yearlyRate, isLocked = false }) {
    super(owner, initialBalance);
    this.yearlyRate = yearlyRate;
    this.isLocked = isLocked;
  }

  canWithdraw(amount) {
    return !this.isLocked && super.canWithdraw(amount);
  }

  addMonthlyInterest() {
    const interest = Math.floor((this.balance * this.yearlyRate) / 100 / 12);
    if (interest > 0) {
      this.deposit(interest);
    }
    return interest;
  }
}

function transfer(from, to, amount) {
  if (from === to) {
    throw new Error('cannot transfer to the same account');
  }
  from.withdraw(amount);
  to.deposit(amount);
}

module.exports = { Account, CreditAccount, SavingsAccount, transfer };
