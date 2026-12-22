# Quiz: Mảng động

1. `size` và `capacity` khác nhau thế nào? Khi nào hai số bằng nhau?
2. Thêm 8 phần tử vào mảng bắt đầu từ sức chứa 1, gấp đôi mỗi lần đầy. Kể các lần dọn nhà và số phần tử chép mỗi lần.
3. Giải thích "khấu hao O(1)" cho người chưa học. Vì sao nó không có nghĩa là lần nào cũng nhanh?
4. Mỗi lần đầy thì rộng thêm 100 ô, có đủ để `append` khấu hao O(1) không?
5. Vì sao `insert` phải dời phần tử từ cuối về?
6. **Đoán output.**
   ```python
   items = [1, 2, 3, None]
   for i in range(3, 1, -1):
       items[i] = items[i - 1]
   items[1] = 9
   print(items)
   ```
7. **Tìm lỗi.** Thu nhỏ ngay khi còn dùng một nửa. Chuỗi thao tác nào làm nó rất chậm?
8. Cho độ phức tạp: `get(i)`, `append`, `insert(0, x)`, `pop()` cuối, tìm theo giá trị.
9. Bạn biết trước sẽ thêm một triệu phần tử trong Java. Làm gì để tránh dọn nhà?
10. Mảng động dư tối đa khoảng bao nhiêu ô so với số phần tử, ngay sau khi gấp đôi?

<details>
<summary>Đáp án gợi ý</summary>

1. Số phần tử thật và số ô đã xin. Bằng nhau khi mảng đầy.
2. Đầy ở 1, 2, 4: chép 1, 2, 4 phần tử, tổng 7. Tới 8 thì vừa đầy, chưa dọn.
3. Tổng chi phí `n` lần chia đều ra là hằng số. Lần trúng lúc dọn nhà vẫn tốn O(n).
4. Không. Số lần dọn tỉ lệ với `n`, tổng vẫn O(n²). Đáp án sai thường gặp: có, vì 100 là nhiều.
5. Đi xuôi thì ghi đè lên phần tử chưa kịp dời.
6. `[1, 9, 2, 3]`.
7. `append`, `pop` lặp lại ở ranh giới: lần nào cũng dọn nhà.
8. O(1), khấu hao O(1), O(n), O(1) (khấu hao, nếu có thu nhỏ), O(n).
9. `new ArrayList<>(1_000_000)`.
10. Gần bằng số phần tử: vừa đầy ở `n` rồi thêm một, sức chứa là 2n.

</details>
