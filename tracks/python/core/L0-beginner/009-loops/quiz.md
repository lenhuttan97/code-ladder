# Quiz: Vòng lặp

1. `while` kiểm tra điều kiện khi nào? Điều gì xảy ra nếu trong vòng lặp
   `while count > 0` bạn quên dòng `count = count - 1`?
2. `range(5)` và `range(1, 6)` cho những số nào? Vì sao `range(1, 6)` không
   có số 6?
3. `range(10, 0, -3)` cho những số nào? Tham số thứ ba có ý nghĩa gì?
4. Phân biệt `break` và `continue`. Cho ví dụ mỗi lệnh một tình huống dùng.
5. Vì sao `for number in 5:` báo lỗi? Sửa lại cho đúng.
6. Viết đoạn code dùng `for` và `range` tính tổng các số từ 1 đến 10, in ra
   kết quả.
7. **Đoán output.**
   ```python
   total = 0
   for number in range(1, 8):
       if number == 5:
           break
       total = total + number
   print(total)
   ```
   Màn hình in gì? Nếu đổi `break` thành `continue` thì in gì?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   for number in range(1, 5, 0):
       print(number)
   ```
   Python báo gì? Vì sao? Nêu một cách sửa để in các số lẻ từ 1 đến 4.
9. **Tìm lỗi.** Một bạn viết:
   ```python
   count = 3
   while count > 0
       print(count)
       count = count - 1
   ```
   Python báo gì? Vì sao? Sửa thế nào?
10. **Tìm lỗi.** Một bạn viết:
    ```python
    for number in 5:
        print(number)
    ```
    Python báo gì? Vì sao? Sửa để in 0, 1, 2, 3, 4.
11. Một bạn nói: "`for number in range(1, 6)` lặp 6 lần vì bắt đầu từ 1."
    Đúng hay sai? Giải thích.

<details>
<summary>Đáp án gợi ý</summary>

1. `while` kiểm tra điều kiện trước mỗi lần lặp, đúng thì chạy khối lệnh rồi
   kiểm tra lại. Quên `count = count - 1` thì `count` luôn bằng 3, điều kiện
   luôn đúng nên vòng lặp chạy mãi (Ctrl-C để dừng). Đáp án sai thường gặp:
   nghĩ `while` chỉ kiểm tra điều kiện một lần.
2. `range(5)` → `0, 1, 2, 3, 4`; `range(1, 6)` → `1, 2, 3, 4, 5`. Điểm kết
   thúc `stop` không được tính, nên 6 không có trong dãy.
3. `10, 7, 4, 1`. Tham số thứ ba là bước nhảy: mỗi lần cộng thêm bước nhảy
   (ở đây -3). Bước nhảy 0 báo `ValueError`.
4. `break` thoát hẳn vòng lặp; `continue` bỏ phần còn lại của lần lặp hiện
   tại rồi sang lần kế tiếp. Ví dụ `break` khi đoán đúng số bí mật; `continue`
   khi gặp số cần bỏ qua (như bỏ số 4) nhưng vẫn lặp tiếp các số sau.
5. `for` cần một dãy để lấy từng phần tử, còn `5` là số nguyên, nên báo
   `TypeError: 'int' object is not iterable`. Sửa: `for number in range(5):`.
6. Ví dụ:
   ```python
   total = 0
   for number in range(1, 11):
       total = total + number
   print(total)
   ```
   Kết quả: `55`.
7. Với `break`: cộng 1, 2, 3, 4 rồi gặp 5 thì thoát → in `10`. Với `continue`:
   bỏ 5 nhưng cộng 6 và 7 → `1+2+3+4+6+7 = 23` → in `23`. Đáp án sai thường
   gặp: với `continue`, quên cộng 6 và 7 rồi vẫn ra 10.
8. `ValueError: range() arg 3 must not be zero`, vì bước nhảy 0 không tạo được
   dãy. Sửa để in số lẻ từ 1 đến 4: `range(1, 5, 2)` (cho 1, 3).
9. `SyntaxError: expected ':'`, vì dòng `while count > 0` thiếu dấu `:`.
   Sửa: `while count > 0:`.
10. `TypeError: 'int' object is not iterable`. Sửa:
    `for number in range(5):` (in 0, 1, 2, 3, 4) hoặc `range(1, 6)` nếu muốn
    in 1 đến 5.
11. Sai. `range(1, 6)` cho `1, 2, 3, 4, 5`, tức 5 lần lặp; số 6 là điểm dừng
    không được tính. Đáp án sai thường gặp: đếm cả hai đầu 1 và 6.

</details>
