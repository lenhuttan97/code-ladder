# Quiz: Toán tử

1. Toán tử gán `=` và gán kết hợp `+=` khác nhau thế nào? Viết ví dụ ngắn với
   `+=`.
2. `10 / 3` in ra gì? `10 % 3` in ra gì? Giải thích ngắn từng giá trị.
3. `let score = 50; score += 5; score -= 3;` sau ba dòng này, `score` bằng bao
   nhiêu?
4. `let x = 1; x++; console.log(x);` in ra gì? Nếu đổi `x++;` thành
   `console.log(x++);` thì cả chương trình in ra những gì?
5. **Đoán output.**
   ```js
   console.log(2 + 3 * 4);
   console.log((2 + 3) * 4);
   ```
   Màn hình in ra gì?
6. `let i = 0; i++; console.log(++i);` in ra gì? Giải thích tại sao.
7. **Tìm lỗi.**
   ```js
   const score = 100;
   score++;
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
8. **Tìm lỗi.**
   ```js
   5++;
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
9. Một bạn viết code dưới đây mong đợi in `6`, nhưng thực in `5`. Giải thích tại
   sao và sửa cho in `6`.
   ```js
   let x = 5;
   x = x++;
   console.log(x);
   ```
10. `+` giữa hai số làm gì? `+` giữa một số và một chuỗi làm gì? (Xem lại bài
    004.)
11. **Đoán output.**
    ```js
    console.log(7 % 2);
    console.log(2 % 7);
    ```
    Màn hình in ra gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `=` gán giá trị cho biến. `score += 5` là viết tắt của `score = score + 5`,
   vừa cộng vừa gán lại. Ví dụ: `let p = 100; p += 10;` → `p` là `110`.
   Đáp án sai thường gặp: nghĩ `+=` so sánh hai giá trị.
2. `10 / 3` → `3.3333333333333335` (không chia hết nên ra số thập phân); `10 % 3` → `1` (dư khi chia 10 cho 3).
3. `score` bằng `52` (50 + 5 = 55, 55 - 3 = 52).
4. `x++` tăng `x` thành `2`, sau đó in `2`. Nếu dùng `console.log(x++);`:
   dòng đó in giá trị cũ `1`, dòng cuối in `2`.
5. In hai dòng:
   ```text
   14
   20
   ```
   (`2 + 3 * 4` = `2 + 12` = `14` vì nhân trước cộng; `(2 + 3) * 4` = `5 * 4` =
   `20` vì ngoặc trước.)
6. In `2`. `i++` làm `i` thành `1`, rồi `++i` làm `i` thành `2` và trả về `2`.
7. `TypeError: Assignment to constant variable.`, vì `const` không cho gán lại
   và `score++` thực chất gán `score = score + 1`. Sửa: đổi `const` thành `let`
   (nếu cần đổi giá trị), hoặc gỡ dòng `score++`.
8. `SyntaxError: Invalid left-hand side expression in postfix operation`, vì
   `++` chỉ dùng trên biến đã khai báo, không dùng trực tiếp trên số `5`. Sửa:
   `let n = 5; n++;`.
9. `x++` tăng `x` thành `6` nhưng trả về giá trị cũ `5`; phép gán lại đặt `5` vào
   `x`. Sửa: viết `x++;` một mình.
10. `+` giữa hai số là cộng số. `+` giữa số và chuỗi là nối chuỗi (xem lại bài
    004: `"5" + 1` cho `"51"`). Đáp án sai thường gặp: cho là `6`.
11. `7 % 2` → `1` (7 chia 2 dư 1); `2 % 7` → `2` (7 vào 2 được 0 lần, còn dư
    nguyên 2). Sai lầm thường gặp: nghĩ `2 % 7` là `0` hoặc `7`.

</details>
