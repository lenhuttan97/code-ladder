# Quiz: Tuple, dict và set

1. Không xem lại bài, nêu một tình huống hợp với từng kiểu: list, tuple, dict,
   set.
2. Viết một dòng tách `person = ("Hoa", 21, "Huế")` thành ba biến. Nếu chỉ viết
   hai biến ở vế trái thì sao?
3. `d["x"]` và `d.get("x")` khác nhau thế nào khi `d` không có khóa `"x"`?
4. Với `d = {"a": 1}`, chạy `d["a"] = 5` rồi `d["b"] = 2`. Dict có mấy cặp?
5. **Đoán output.**
   ```python
   counts = {}
   for letter in "banana":
       counts[letter] = counts.get(letter, 0) + 1
   print(counts)
   ```
6. **Đoán output.**
   ```python
   ages = {"Lan": 20, "Minh": 22}
   print(20 in ages)
   print("Lan" in ages)
   print(len({"x", "y", "x"}))
   ```
7. **Tìm lỗi.** Bạn này muốn gom email không trùng. Sửa một chỗ.
   ```python
   emails = {}
   for email in ["a@x.vn", "b@x.vn", "a@x.vn"]:
       emails.add(email)
   print(len(emails))
   ```
8. Điền phép toán: `team_a ____ team_b` cho người ở cả hai đội;
   `team_a ____ team_b` cho người chỉ ở đội A.
9. Vì sao `("A", 5)` làm khóa dict được còn `["A", 5]` thì không?
10. Một bạn viết `first = my_set[0]` để lấy phần tử đầu của set. Vì sao cách
    này không chạy được?
11. Viết vòng lặp in mỗi dòng `tên: tuổi` từ `ages` ở câu 6, lấy cả khóa và giá
    trị cùng lúc.

<details>
<summary>Đáp án gợi ý</summary>

1. Ví dụ: list cho các việc cần làm; tuple cho tọa độ (x, y); dict cho giá theo
   tên món; set cho các mã đã quét, không tính trùng. Tình huống khác vẫn đúng
   nếu lý do hợp với bảng ở mục 4.
2. `name, age, city = person`. Thiếu biến thì Python báo `ValueError` vì số
   biến không khớp số phần tử.
3. `d["x"]` báo `KeyError`; `d.get("x")` trả về `None`. Có đối số thứ hai thì
   `get` trả về đối số đó.
4. Hai cặp: `{'a': 5, 'b': 2}`. Gán vào khóa đã có là ghi đè, không thêm cặp.
5. `{'b': 1, 'a': 3, 'n': 2}`, theo thứ tự gặp lần đầu.
6. `False`, `True`, `2`. `in` trên dict kiểm tra khóa; `20` là giá trị. Đáp án
   sai thường gặp: `True` ở dòng đầu.
7. `{}` là dict nên báo `AttributeError: 'dict' object has no attribute 'add'`.
   Sửa thành `emails = set()`; khi đó in `2`.
8. `&` và `-`.
9. Khóa phải là giá trị không đổi nội dung được. Tuple chứa chuỗi và số thỏa
   điều này; list thì sửa được.
10. Set không có vị trí nên không lấy theo chỉ số. Python báo
    `TypeError: 'set' object is not subscriptable`. Cần thứ tự thì dùng list.
11. ```python
    for name, age in ages.items():
        print(f"{name}: {age}")
    ```
    Lỗi thường gặp: quên `.items()`; khi đó vòng lặp chỉ đưa ra khóa.

</details>
