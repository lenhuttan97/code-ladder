# Quiz: Vòng lặp

1. `for` và `while` khác nhau như thế nào? Khi nào dùng `for`, khi nào dùng
   `while`?
2. Viết vòng lặp `for...of` in từng ký tự của chuỗi `"ab"`, mỗi ký tự một dòng.
3. `break` và `continue` khác nhau thế nào?
4. `for (let i = 1; i < 5; i++)` lặp bao nhiêu lần? Muốn thêm một lần nữa
   thì sửa thế nào?
5. **Tìm lỗi.** Chạy đoạn này rồi terminal không trả lại dấu nhắc. Vì sao? Tắt và
   sửa thế nào?
   ```js
   let n = 0;
   while (n < 3) { console.log(n); }
   ```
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
10. Viết đoạn code tính tổng các số chẵn từ 2 đến 10. Tổng là bao nhiêu?

<details>
<summary>Đáp án gợi ý</summary>

1. `for` dùng khi biết trước số lần lặp (có khởi tạo, điều kiện, bước) — lặp
   một số lần cố định. `while` dùng khi chỉ biết điều kiện dừng, số lần lặp
   không biết trước. Dùng `for` cho lặp một số lần cố định, `while` cho lặp theo điều kiện.
2. `for (const letter of "ab") { console.log(letter); }`, in `a` rồi `b`.
3. `break` thoát hoàn toàn vòng lặp; `continue` bỏ qua phần còn lại của lần
   lặp hiện tại, nhảy đến lần tiếp theo. Đáp án sai thường gặp: nghĩ hai lệnh
   giống nhau.
4. 4 lần (i = 1, 2, 3, 4). `i < 5` dừng khi i bằng 5, không lặp lần i = 5.
   Đáp án sai thường gặp: nghĩ 5 lần. Cách dùng: `i <= 5` nếu muốn lặp đến 5.
5. `n` không đổi nên `n < 3` đúng mãi: vòng lặp vô hạn, in `0` liên tục. Tắt bằng
   `Ctrl + C`. Sửa: thêm `n++;` trong khối lệnh.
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
10. ```js
    let sum = 0;
    for (let i = 2; i <= 10; i += 2) { sum += i; }
    console.log(sum);
    ```
    Tổng là `30`. Đáp án sai thường gặp: `20`, do viết `i < 10`.

</details>
