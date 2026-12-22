# Quiz: Mini-project tài khoản ngân hàng

1. Vì sao `transfer` là hàm chứ không phải phương thức của `Account`?
2. Vì sao dùng `int` cho tiền? Cho một ví dụ `float` ra kết quả bất ngờ.
3. `except BankError` có bắt `NotEnoughMoneyError` không? Ngược lại thì sao?
4. Trong `transfer`, đổi thứ tự hai dòng thì hỏng trong tình huống nào?
5. `_balance` có dấu gạch dưới nghĩa là gì? Python có chặn truy cập từ ngoài không?
6. **Đoán output.**
   ```python
   class Account:
       min_balance = 0


   class Savings(Account):
       min_balance = 50


   a = Savings()
   a.min_balance = 10
   print(Account.min_balance, Savings.min_balance, a.min_balance)
   ```
7. **Đoán output.**
   ```python
   print(100000 * 5 // 100 // 12)
   ```
8. **Tìm lỗi.** Lãi được cộng nhưng lịch sử không có. Nguyên nhân?
   ```python
   def add_interest(self):
       self._balance = self._balance + self._balance * 6 // 100
   ```
9. Kể ba trường hợp **sai** mà file kiểm tra của `withdraw` nên có.
10. Cần thêm loại tài khoản học sinh: rút tối đa 200000 mỗi lần. Bạn sửa hay viết
    thêm gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Nó tác động tới hai tài khoản ngang nhau, không thuộc riêng bên nào.
2. `float` không ghi chính xác được nhiều số thập phân: `0.1 + 0.2` cho
   `0.30000000000000004`.
3. Có, vì loại con là một `BankError`. Ngược lại thì không: bắt
   `NotEnoughMoneyError` sẽ để lọt các `BankError` khác.
4. Khi người gửi thiếu tiền: người nhận đã được cộng rồi mới báo lỗi.
5. Quy ước "chỉ dùng trong lớp". Python không chặn.
6. `0 50 10`. Gán qua đối tượng chỉ tạo thuộc tính riêng cho `a`.
7. `416` (5000 chia 12, làm tròn xuống).
8. Sửa thẳng `_balance`, không đi qua `deposit` nên không ghi lịch sử.
9. Rút quá số dư, rút 0, rút số âm. Sau mỗi lần, số dư phải giữ nguyên.
10. Viết lớp con `StudentAccount(Account)` ghi đè `withdraw`: kiểm tra mức 200000
    rồi gọi `super().withdraw(amount)`. Không sửa `Account`.

</details>
