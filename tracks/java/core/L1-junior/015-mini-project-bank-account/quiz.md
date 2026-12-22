# Quiz: Mini-project tài khoản ngân hàng

1. Bất biến của `BankAccount` là gì? Kể mọi phương thức có thể phá nó nếu viết sai.
2. Vì sao `owner` là `final` còn `balance` thì không?
3. Vì sao `BankAccount` không có `Scanner`?
4. Trong `transferTo`, đổi thành gửi trước rút sau thì hỏng thế nào?
5. Cho hai lý do chọn `long` thay cho `double` và `int`.
6. **Đoán output.** Tài khoản mới, `deposit(100)`, `withdraw(150)`, `withdraw(60)`, `deposit(0)`. Số dư? Mỗi lần
   trả về gì?
7. **Đoán output.** `System.out.println(2_147_483_647 + 1);`
8. **Tìm lỗi.** Người nhận được tiền dù người gửi không đủ. Nhìn vào đâu trong code gọi `withdraw`?
9. Không có `setBalance`. Nhân viên cần sửa sai sót thì nên thêm phương thức thế nào?
10. `lan.transferTo(lan, 50)` cho kết quả gì? Có phá bất biến không?

<details>
<summary>Đáp án gợi ý</summary>

1. Số dư không âm. `withdraw`, `deposit` (nếu nhận số âm), `transferTo`.
2. Chủ không đổi trong đời tài khoản; số dư thay đổi liên tục.
3. Để dùng lại với giao diện khác và kiểm tra được mà không cần gõ phím.
4. Người gửi thiếu tiền thì người nhận đã được cộng rồi.
5. `double` sai số với số thập phân; `int` tràn khi vượt khoảng 2,1 tỷ.
6. `40`; `true`, `false`, `true`, `false`.
7. `-2147483648`, tràn số.
8. Giá trị `boolean` trả về bị bỏ qua. Phải kiểm tra, hoặc dùng `transferTo`.
9. Một hành động có tên và lý do, ví dụ `adjust(long amount, String reason)`, vẫn kiểm tra bất biến.
10. Rút 50 rồi gửi lại 50, số dư như cũ, trả về `true` nếu đủ tiền. Không phá bất biến, nhưng thường nên từ chối.

</details>
