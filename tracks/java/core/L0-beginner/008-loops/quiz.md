# Quiz: Vòng lặp

1. Vòng lặp `for` dùng khi nào?
2. `for (int i = 1; i <= 5; i++)` in ra gì?
3. `for-each` dùng để làm gì?
4. `while` và `do-while` khác nhau ở đâu?
5. `break` và `continue` khác nhau ở đâu?
6. Dự đoán output:
   ```java
   for (int i = 1; i <= 3; i++) {
       if (i == 2) continue;
       System.out.println(i);
   }
   ```
7. Tìm lỗi:
   ```java
   int i = 1;
   while (i <= 3) {
       System.out.println(i);
   }
   ```
   Vì sao chương trình không dừng, sửa như thế nào?
8. `for (int i = 1; i < 5; i++)` in bao nhiêu lần?

<details>
<summary>Đáp án gợi ý</summary>

1. Khi biết trước số lần lặp.
2. `1`, `2`, `3`, `4`, `5` (mỗi số một dòng).
3. Duyệt từng phần tử của mảng hoặc chuỗi, không cần biến chỉ số.
4. `while` kiểm tra điều kiện ở đầu (có thể không chạy lần nào); `do-while` chạy ít nhất một lần, kiểm tra điều kiện ở cuối.
5. `break` thoát khỏi vòng lặp; `continue` bỏ qua phần còn lại của lần lặp hiện tại, sang lần tiếp theo.
6. `1`, `3` (lúc `i = 2` bị `continue` bỏ qua).
7. Thiếu `i++` nên điều kiện `i <= 3` luôn đúng, chương trình lặp vĩnh viễn. Sửa: thêm `i++;` trong vòng lặp.
8. 4 lần (`i = 1, 2, 3, 4`; dừng khi `i = 5` vì `i < 5` sai).

</details>
