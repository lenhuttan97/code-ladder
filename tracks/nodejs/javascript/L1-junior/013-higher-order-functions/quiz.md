# Quiz: Hàm bậc cao

1. Callback là gì? Ai gọi nó?
2. Mảng 10 phần tử qua `map`: độ dài kết quả? Qua `filter` thì sao?
3. Lập bảng `sum` từng bước của `[4, 1, 6].reduce((sum, n) => sum + n, 10)`.
4. Vì sao nên luôn ghi giá trị ban đầu cho `reduce`?
5. **Đoán output.**
   ```js
   const r = [1, 2, 3].forEach((n) => n * 2);
   console.log(r);
   ```
6. **Đoán output.**
   ```js
   console.log([3, 8, 5].filter((n) => n > 4).map((n) => n + 1));
   ```
7. **Tìm lỗi.** `users.map((u) => { u.name })` ra toàn `undefined`.
8. **Tìm lỗi.** `items.filter((x) => x.price = 0)` luôn trả về mảng rỗng, còn làm hỏng dữ liệu. Vì sao?
9. Khi nào vòng `for...of` hợp hơn các phương thức này? Nêu hai trường hợp.
10. Dùng `reduce` đếm số phần tử `true` trong `[true, false, true]`.

<details>
<summary>Đáp án gợi ý</summary>

1. Hàm được đưa vào hàm khác; phương thức nhận nó sẽ gọi cho từng phần tử.
2. 10; từ 0 tới 10.
3. 10 → 14 → 15 → 21.
4. Mảng rỗng không báo lỗi, và kiểu của kết quả rõ ràng.
5. `undefined`. Đáp án sai thường gặp: `[2, 4, 6]`.
6. `[ 9, 6 ]`.
7. Có ngoặc nhọn mà không `return`. Viết `(u) => u.name`.
8. `=` là gán, gán 0 cho mọi `price` và trả về 0 (coi là sai). Dùng `===`.
9. Cần dừng sớm; phép gộp phức tạp khiến `reduce` khó đọc; cần `await` tuần tự.
10. `flags.reduce((count, flag) => (flag ? count + 1 : count), 0)` cho 2.

</details>
