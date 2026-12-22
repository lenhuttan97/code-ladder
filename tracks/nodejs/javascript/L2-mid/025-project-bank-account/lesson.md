---
title: "Mini-project: tài khoản ngân hàng"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/020-scope-hoisting
  - tracks/nodejs/javascript/L2-mid/021-closures
  - tracks/nodejs/javascript/L2-mid/022-this-binding
  - tracks/nodejs/javascript/L2-mid/023-prototypes
  - tracks/nodejs/javascript/L2-mid/024-classes
status: verified
scene3d: null
sources:
  - https://javascript.info/class-inheritance
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô hình hóa ba loại tài khoản bằng class và kế thừa.
2. Giữ số dư và lịch sử không thể sửa từ bên ngoài.
3. Đặt một quy tắc ở đúng một chỗ, để lớp con chỉ phải khai báo điểm khác biệt.
4. Viết hàm chuyển tiền không làm mất hoặc sinh thêm tiền khi có lỗi.

# Giải thích

Dự án này dùng class (024), private field, `this` (022) và closure đã học. Không có cú pháp mới.

## Yêu cầu

1. Mọi tài khoản: nạp, rút, xem số dư, xem lịch sử. Số tiền phải là số nguyên dương.
2. Tài khoản thường: không rút quá số dư.
3. Tài khoản tín dụng: được âm tới một hạn mức.
4. Tài khoản tiết kiệm: có lãi hàng tháng; khi đang khóa kỳ hạn thì không rút được.
5. Chuyển tiền giữa hai tài khoản.

## Tìm điểm giống và điểm khác

Nạp, rút, ghi lịch sử đều giống nhau ở ba loại. Chúng chỉ khác nhau ở câu hỏi: **"có được rút số này không?"**. Vì vậy:

- `Account` giữ toàn bộ quy trình rút tiền;
- câu hỏi trên tách thành `canWithdraw(amount)` và `limit`, để lớp con ghi đè.

Nếu mỗi lớp con tự viết lại cả `withdraw`, thì có ba chỗ kiểm tra số tiền và ba chỗ ghi lịch sử, rồi sẽ có chỗ bị quên.

## Tiền là số nguyên

`0.1 + 0.2` không bằng `0.3` trong JavaScript (bài 017). Lưu tiền bằng đơn vị nhỏ nhất, như đồng hoặc cent, và chỉ nhận số nguyên.

# Ví dụ

## Ví dụ mẫu (I Do): `accounts.js`

```javascript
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
```

Lý do của từng quyết định:

- `#record` là nơi **duy nhất** thay đổi số dư, nên số dư và lịch sử không thể lệch nhau.
- `history` trả về bản sao của từng mục. Trả về mảng thật thì ai cũng thêm bớt được.
- Số dư ban đầu đi qua `deposit`, nên cũng được kiểm tra và có trong lịch sử.
- `Number.isSafeInteger` từ chối `1.5`, `NaN`, `Infinity` và cả chuỗi `'10'`.
- `CreditAccount` chỉ khai báo giới hạn khác. `SavingsAccount` thêm điều kiện rồi hỏi tiếp lớp cha bằng `super.canWithdraw`.
- `transfer` rút **trước**, nạp **sau**. Rút không được thì có lỗi và chưa ai bị thay đổi.

`module.exports` và `require` chia chương trình thành hai file. Đó là cách cũ của Node.js; bài 026 dạy cách mới.

Dùng thử (`demo.js`):

```javascript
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
```

```
300 -250
Error: Lan: not enough money for 301
Error: Minh: not enough money for 51
Error: Hoa: not enough money for 1
RangeError: amount must be a positive whole number, got 0.1
Error: cannot transfer to the same account
interest: 6000 balance: 1206000
[
  { type: 'deposit', change: 500, balance: 500 },
  { type: 'withdraw', change: -200, balance: 300 }
]
```

Lịch sử của Lan không có mục `fake`: nó chỉ được thêm vào bản sao.

## Cùng làm (We Do): tài khoản có phí rút

Thêm `FeeAccount`: mỗi lần rút tốn thêm phí cố định. Điền chỗ trống:

```js
class FeeAccount extends Account {
  #fee;

  constructor(owner, initialBalance, fee) {
    ____;
    this.#fee = fee;
  }

  canWithdraw(amount) {
    return super.canWithdraw(____);
  }

  withdraw(amount) {
    super.withdraw(____);
  }
}
```

Gợi ý: `super.withdraw(x)` tự gọi `this.canWithdraw(x)`. Nếu cộng phí ở **cả hai** phương thức thì phí bị tính mấy lần trong lần kiểm tra?

Đáp án: `super(owner, initialBalance)`. Chỉ cộng phí ở `withdraw`: `super.withdraw(amount + this.#fee)`, và **bỏ** phương thức `canWithdraw`. Nếu giữ cả hai, lần kiểm tra bên trong sẽ cộng phí hai lần và từ chối nhầm. Đây là cái bẫy thường gặp khi ghi đè nhiều phương thức gọi lẫn nhau.

## Tự làm (You Do)

1. Viết `check_accounts.js` kiểm tra các trường hợp sau bằng `assert`: số tiền sai kiểu, rút quá số dư, chuyển tiền thất bại không đổi số dư **cả hai bên**, tín dụng đúng tới hạn mức.
2. Thêm `toString()` để `` `${account}` `` in ra `Lan: 300`.
3. Thêm giới hạn "tối đa 3 lần rút mỗi tháng" cho tiết kiệm. Đặt quy tắc ở phương thức nào?

Lời giải bài 1:

```javascript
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
```

```
all checks passed
```

Bài 3: trong `canWithdraw` của `SavingsAccount`, đếm từ lịch sử hoặc giữ một biến đếm riêng. `withdraw` không phải sửa.

# Lỗi hay gặp

```javascript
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
```

Kết quả của `misconceptions.js`:

```
decimals: 0.30000000000000004
anyone can write: 1000000 history: []
not enough money 10 50
```

1. **Lưu tiền bằng số thập phân.** Sai số tích lũy dần qua nhiều giao dịch.
2. **Để `balance` là thuộc tính thường.** Bất kỳ dòng code nào cũng gán được, và lịch sử không biết gì.
3. **Nạp trước, rút sau.** Bên nhận có thêm 50 dù bên gửi không đủ tiền: tiền sinh ra từ hư không.
4. **Kiểm tra bằng `if (type === 'credit')` trong lớp cha.** Thêm loại mới là phải sửa lớp cha. Để lớp con ghi đè thì không cần.

Cần biết giới hạn của bài: đây là dữ liệu trong bộ nhớ của một chương trình. Hệ thống thật dùng giao dịch của cơ sở dữ liệu (`database/core#019`).

# Tóm tắt

- Quy trình chung ở lớp cha; lớp con chỉ trả lời câu hỏi khác nhau.
- Một phương thức private duy nhất thay đổi trạng thái.
- Trả ra bản sao, không trả ra dữ liệu bên trong.
- Làm bước có thể thất bại trước.

Bài tiếp theo: `026-es-modules`, chia chương trình thành nhiều file bằng `import` và `export`.
