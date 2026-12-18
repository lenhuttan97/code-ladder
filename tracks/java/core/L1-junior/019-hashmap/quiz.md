# Quiz: HashMap

1. `map.put("a", 1)` rồi `map.put("a", 2)`. `map.get("a")` bằng bao nhiêu? Lệnh `put` thứ hai trả về gì?
2. `get` một key chưa có thì trả về gì? Dùng phương thức nào để có giá trị mặc định?
3. Duyệt một `HashMap` bằng cách nào để lấy cả key và value?
4. `HashMap` có đảm bảo thứ tự duyệt không? Muốn giữ thứ tự thêm vào thì dùng lớp nào?
5. `HashMap` dùng `hashCode` và `equals` để làm gì?
6. Đoạn sau in ra gì, và vì sao? `class Point` chỉ có hai trường `x`, `y`, không có `equals`/`hashCode`:
   `map.put(new Point(1, 2), "A"); System.out.println(map.get(new Point(1, 2)));`
7. Nêu một cách sửa đoạn trên.
8. Vì sao không nên dùng `ArrayList` làm key rồi sửa nó sau khi `put`?

<details>
<summary>Đáp án gợi ý</summary>

1. `2`. `put` thứ hai trả về value cũ: `1`.
2. `null`. Dùng `getOrDefault(key, giaTriMacDinh)`.
3. Duyệt `map.entrySet()`, mỗi phần tử có `getKey()` và `getValue()`.
4. Không. `LinkedHashMap` giữ thứ tự thêm vào; `TreeMap` sắp xếp theo key.
5. `hashCode` chọn ngăn (bucket), `equals` tìm đúng key trong ngăn. Trung bình O(1).
6. In `null`. Hai `Point(1, 2)` là hai object khác nhau; không có `equals`/`hashCode` thì so sánh theo địa chỉ.
7. Đổi `Point` thành `record Point(int x, int y) {}`, hoặc tự viết cả `equals` và `hashCode`.
8. Sửa key làm `hashCode` đổi, map tìm sai ngăn nên `get` trả `null`.

</details>
