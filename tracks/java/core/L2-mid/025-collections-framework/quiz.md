# Quiz: Collections Framework

Trả lời mà không mở lại bài.

1. Chọn interface: (a) các email đã đăng ký; (b) hàng khách chờ thanh toán; (c) giá theo mã sản phẩm; (d) các bước nấu ăn.
2. `HashMap`, `LinkedHashMap`, `TreeMap` khác nhau ở điểm nào?
3. Vì sao nên viết `List<String> a = new ArrayList<>()` thay vì `ArrayList<String> a = ...`?
4. Đoán kết quả: `new TreeSet<>(List.of("c", "a", "b", "a"))`.
5. `List<Integer> n = [5, 6, 7]`. `n.remove(1)` để lại gì? Làm sao xóa **số** 7?
6. Đoạn sau có thể ném lỗi gì? Viết lại.

   ```java
   for (String s : names) {
       if (s.isBlank()) names.remove(s);
   }
   ```

7. `Collections.unmodifiableList(a)` và `List.copyOf(a)`: sau khi `a.add("x")`, cái nào có `"x"`?
8. Điểm từ 0 tới 10 đổi sang xếp loại theo mốc 0, 5, 8. `TreeMap` giúp gì?

<details><summary>Đáp án gợi ý</summary>

1. (a) `Set`; (b) `Queue`; (c) `Map`; (d) `List`.
2. Không có thứ tự; thứ tự thêm vào; sắp theo khóa.
3. Đổi lớp cài đặt chỉ sửa một chỗ, và code không vô tình phụ thuộc vào chi tiết của `ArrayList`.
4. `[a, b, c]`.
5. `[5, 7]`. `n.remove(Integer.valueOf(7))`.
6. `ConcurrentModificationException`. `names.removeIf(String::isBlank)`.
7. `unmodifiableList`, vì nó chỉ là cửa sổ nhìn vào `a`.
8. `floorEntry(điểm)` trả về ngay mốc phù hợp, không cần chuỗi `if`.

</details>
