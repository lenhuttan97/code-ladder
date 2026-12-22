# Quiz: Toán tử

1. Toán tử `%` làm gì? Viết một ví dụ đưa kết quả `10 % 3`.
2. Phân biệt `=` và `==`. Mỗi dấu dùng ở đâu?
3. `7 / 3` với hai số `int` kết quả là bao nhiêu? `7 % 3` kết quả là bao nhiêu?
4. `x += 1` tương đương với câu lệnh gán đầy đủ nào?
5. `true && false` kết quả là gì? `true || false` kết quả là gì? `!false` kết quả là gì?
6. `10 + 2 * 3` kết quả là bao nhiêu? Nếu muốn kết quả `36`, viết lại biểu thức dùng ngoặc.
7. Dự đoán output:
   ```java
   int a = 7;
   int b = 3;
   System.out.println(a == b);
   System.out.println(a != b);
   ```
8. Tìm lỗi:
   ```java
   int x = 5;
   if (x = 5) {
       System.out.println("x");
   }
   ```
   Thông báo lỗi thực là gì, sửa như thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. `%` chia lấy dư (lấy số dư sau khi chia). `10 % 3 = 1`.
2. `=` gán giá trị cho biến; `==` so sánh hai giá trị trả về `boolean`. `=` dùng ở lệnh gán, `==` dùng ở điều kiện so sánh.
3. `2` (chia nguyên lấy phần nguyên), `1` (dư).
4. `x = x + 1`.
5. `false`, `true`, `true`.
6. `16` (`*` trước `+`). Dùng `(10 + 2) * 3` để lấy `36`.
7. `false`, rồi `true`.
8. `error: incompatible types: int cannot be converted to boolean`. `=` gán (kết quả `int`), nhưng `if` cần `boolean`. Sửa: `if (x == 5)`.

</details>
