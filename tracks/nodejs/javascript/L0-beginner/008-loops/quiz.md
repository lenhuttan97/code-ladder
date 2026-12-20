# Quiz: Vòng lặp

1. `for` và `while` khác nhau như thế nào? Khi nào dùng `for`, khi nào dùng
   `while`?
2. `for...of` qua mảng `["táo", "xoài"]` in ra gì? Qua chuỗi `"ab"` in ra gì?
3. `break` và `continue` khác nhau thế nào? (hiểu lầm)
4. `for (let i = 1; i < 5; i++)` lặp bao nhiêu lần? Tại sao không phải 5 lần?
   (hiểu lầm)
5. Nếu quên tăng biến trong `while`, điều gì xảy ra?
6. **Đoán output.**
   ```js
   for (let i = 1; i <= 3; i++) console.log(i);
   ```
   Màn hình in ra gì?
7. **Đoán output.**
   ```js
   let n = 0;
   while (n < 2) { console.log(n); n++; }
   ```
   Màn hình in ra gì?
8. **Đoán output.**
   ```js
   for (let i = 1; i <= 5; i++) { if (i === 3) { break; } console.log(i); }
   ```
   Màn hình in ra gì?
9. **Đoán output.**
   ```js
   for (let i = 1; i <= 3; i++) { if (i === 2) { continue; } console.log(i); }
   ```
   Màn hình in ra gì?
10. **Điền vào chỗ trống.**
    `____` thoát hẳn vòng lặp, `____` chỉ bỏ qua lần lặp hiện tại.

<details>
<summary>Đáp án gợi ý</summary>

1. `for` dùng khi biết trước số lần lặp (có khởi tạo, điều kiện, bước) — lặp
   một số lần cố định. `while` dùng khi chỉ biết điều kiện dừng, số lần lặp
   không biết trước. Dùng `for` cho lặp một số lần cố định, `while` cho lặp theo điều kiện.
2. Qua mảng: `qua: táo`, rồi `qua: xoài`. Qua chuỗi: `chu: a`, rồi `chu: b`.
3. `break` thoát hoàn toàn vòng lặp; `continue` bỏ qua phần còn lại của lần
   lặp hiện tại, nhảy đến lần tiếp theo. Đáp án sai thường gặp: nghĩ hai lệnh
   giống nhau.
4. 4 lần (i = 1, 2, 3, 4). `i < 5` dừng khi i bằng 5, không lặp lần i = 5.
   Đáp án sai thường gặp: nghĩ 5 lần. Cách dùng: `i <= 5` nếu muốn lặp đến 5.
5. Điều kiện `while` luôn đúng, vòng lặp không bao giờ dừng (vòng lặp vô hạn),
   chương trình bị treo. Luôn thay đổi biến điều kiện bên trong `while`.
6. In ba dòng:
   ```text
   1
   2
   3
   ```
7. In hai dòng:
   ```text
   0
   1
   ```
   (`n` bắt đầu 0, in 0 rồi tăng thành 1; lặp lại in 1 rồi tăng thành 2, điều
   kiện `n < 2` sai, dừng.)
8. In hai dòng:
   ```text
   1
   2
   ```
   (`break` khi i bằng 3 thoát luôn, không in 3.)
9. In hai dòng:
   ```text
   1
   3
   ```
   (`continue` khi i bằng 2 bỏ qua lần đó, không in 2.)
10. `break` thoát hẳn vòng lặp, `continue` chỉ bỏ qua lần lặp hiện tại.

</details>
