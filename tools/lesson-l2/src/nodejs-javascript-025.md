title: Mini-project: tài khoản ngân hàng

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

@@code accounts.js

Lý do của từng quyết định:

- `#record` là nơi **duy nhất** thay đổi số dư, nên số dư và lịch sử không thể lệch nhau.
- `history` trả về bản sao của từng mục. Trả về mảng thật thì ai cũng thêm bớt được.
- Số dư ban đầu đi qua `deposit`, nên cũng được kiểm tra và có trong lịch sử.
- `Number.isSafeInteger` từ chối `1.5`, `NaN`, `Infinity` và cả chuỗi `'10'`.
- `CreditAccount` chỉ khai báo giới hạn khác. `SavingsAccount` thêm điều kiện rồi hỏi tiếp lớp cha bằng `super.canWithdraw`.
- `transfer` rút **trước**, nạp **sau**. Rút không được thì có lỗi và chưa ai bị thay đổi.

`module.exports` và `require` chia chương trình thành hai file. Đó là cách cũ của Node.js; bài 026 dạy cách mới.

Dùng thử (`demo.js`):

@@code demo.js

@@out demo.js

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

@@code check_accounts.js

@@out check_accounts.js

Bài 3: trong `canWithdraw` của `SavingsAccount`, đếm từ lịch sử hoặc giữ một biến đếm riêng. `withdraw` không phải sửa.

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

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
=====QUIZ
# Quiz: Tài khoản ngân hàng

Trả lời mà không mở lại bài.

1. Ba loại tài khoản khác nhau ở câu hỏi nào? Thiết kế đã tận dụng điều đó ra sao?
2. Vì sao chỉ một phương thức `#record` được thay đổi số dư?
3. `transfer` nạp trước rồi mới rút thì hỏng thế nào khi bên gửi thiếu tiền?
4. Vì sao từ chối `deposit(0.1)`? Muốn hỗ trợ xu lẻ thì lưu thế nào?
5. `account.history.push(...)` có làm hỏng lịch sử không? Vì sao?
6. Một test chỉ kiểm tra "chuyển quá số dư thì ném lỗi". Nó bỏ sót điều gì?
7. Thêm loại "tài khoản sinh viên: rút tối đa 500 mỗi lần". Viết phần khác biệt.
8. Lớp con ghi đè cả `canWithdraw` lẫn `withdraw`, đều cộng phí. Lỗi gì xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. "Có được rút số này không?" Lớp cha giữ quy trình, lớp con ghi đè `canWithdraw` hoặc `limit`.
2. Để số dư và lịch sử luôn khớp nhau.
3. Bên nhận đã có tiền mà bên gửi không bị trừ.
4. Số thập phân có sai số. Lưu bằng đơn vị nhỏ nhất (xu), dạng số nguyên.
5. Không: getter trả về bản sao.
6. Không kiểm tra số dư hai bên còn nguyên sau lỗi.
7. `canWithdraw(amount) { return amount <= 500 && super.canWithdraw(amount); }`
8. `withdraw` của cha gọi lại `canWithdraw` của con, nên phí bị cộng hai lần khi kiểm tra và từ chối nhầm.

</details>
