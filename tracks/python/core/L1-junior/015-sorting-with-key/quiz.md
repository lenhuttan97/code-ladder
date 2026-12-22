# Quiz: Sắp xếp với key

1. `sorted(data)` và `data.sort()` khác nhau ở hai điểm nào?
2. Giải thích `key` làm gì, bằng lời của bạn. Các phần tử trong kết quả có bị
   hàm `key` làm thay đổi không?
3. **Đoán output.**
   ```python
   words = ["bb", "a", "cc", "d"]
   print(sorted(words, key=len))
   ```
4. **Đoán output.**
   ```python
   numbers = [3, 1, 2]
   result = numbers.sort()
   print(numbers)
   print(result)
   ```
5. Điền `key` để xếp `(tên, tuổi)` theo tuổi giảm dần, trùng tuổi thì tên tăng
   dần: `sorted(people, key=lambda p: ____)`.
6. Vì sao ở câu 5 không dùng `key=lambda p: (p[1], p[0]), reverse=True`?
7. **Tìm lỗi.** `sorted(names, key=str.lower())` báo lỗi. Sai ở đâu?
8. "Sắp xếp ổn định" nghĩa là gì? Cho một ví dụ hai dòng dữ liệu.
9. Muốn xếp theo lớp, trong mỗi lớp theo tên, bằng hai lượt sắp xếp. Lượt nào
   làm trước? Nếu làm ngược lại thì sao?
10. **Đoán output**, rồi sửa để ra thứ tự số đúng.
    ```python
    print(sorted(["100", "20", "3"]))
    ```
11. `sorted({"b": 1, "a": 2})` trả về gì? Muốn các cặp xếp theo giá trị thì viết
    thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. `sorted` trả về list mới và nhận được nhiều kiểu (tuple, set, dict...);
   `sort()` sửa ngay list đó, trả về `None` và chỉ có ở list.
2. `key` là hàm được gọi cho từng phần tử; kết quả của nó dùng để so. Phần tử
   trong kết quả vẫn y nguyên.
3. `['a', 'd', 'bb', 'cc']`. Cùng độ dài thì giữ thứ tự gốc.
4. `[1, 2, 3]` rồi `None`. Đáp án sai thường gặp: hai dòng giống nhau.
5. `(-p[1], p[0])`.
6. `reverse=True` đảo cả hai tiêu chí, nên người trùng tuổi sẽ xếp theo tên giảm
   dần.
7. Có ngoặc nên `str.lower()` bị gọi ngay và báo thiếu đối số. `key` cần bản
   thân hàm: `key=str.lower`.
8. Hai phần tử có `key` bằng nhau giữ thứ tự ban đầu. Ví dụ
   `[("An", 8), ("Hoa", 8)]` xếp theo điểm thì An vẫn trước Hoa.
9. Xếp theo tên trước, theo lớp sau. Làm ngược lại thì kết quả cuối xếp theo
   tên, còn lớp chỉ được giữ giữa những người trùng tên.
10. In `['100', '20', '3']` vì so theo ký tự. Sửa:
    `sorted(["100", "20", "3"], key=int)` cho `['3', '20', '100']`.
11. `['a', 'b']`, tức là các khóa. Theo giá trị:
    `sorted(d.items(), key=lambda item: item[1])`, cho `[('b', 1), ('a', 2)]`.

</details>
