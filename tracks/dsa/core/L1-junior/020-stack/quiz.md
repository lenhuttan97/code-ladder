# Quiz: Ngăn xếp

1. Phát biểu dấu hiệu chung của bài cần stack.
2. Vì sao đếm số dấu mở và đóng không đủ để kiểm tra ngoặc?
3. Viết trạng thái stack khi đọc `{[]}(`. Kết quả là gì?
4. Tính `["4", "13", "5", "/", "+"]`, ghi stack từng bước.
5. Vì sao `-7 // 2` không dùng được cho đề 150?
6. Min Stack: vì sao một biến `minimum` là không đủ?
7. **Đoán output.** Đẩy 3, 1, 1, 2 vào Min Stack rồi lấy ba lần. Nhỏ nhất sau mỗi lần lấy?
8. **Tìm lỗi.** Hàm kiểm tra ngoặc trả về `True` cho `"["`. Thiếu gì?
9. **Tìm lỗi.** Kết quả đúng với `+` và `*`, sai với `-`. Nhìn vào đâu?
10. Chỉ có một loại ngoặc tròn. Thay stack bằng gì để dùng O(1) bộ nhớ?

<details>
<summary>Đáp án gợi ý</summary>

1. Có thứ phải để dành, và khi cần lại thì cần cái gần nhất.
2. Không kiểm được thứ tự và loại: `([)]`.
3. `{`, `{[`, `{`, trống, `(`. Còn phần tử nên `False`.
4. `[4]`, `[4,13]`, `[4,13,5]`, `[4,2]`, `[6]`. Bằng 6.
5. `//` làm tròn xuống thành -4; đề cần cắt về 0 thành -3.
6. Khi lấy phần tử nhỏ nhất ra, không biết nhỏ nhất trước đó.
7. Sau khi lấy 2: 1; lấy 1: 1; lấy 1: 3.
8. `return not waiting` ở cuối.
9. Thứ tự hai lần `pop`: lần đầu là vế phải.
10. Một biến đếm: mở thì cộng, đóng thì trừ, không được âm, cuối cùng bằng 0.

</details>
