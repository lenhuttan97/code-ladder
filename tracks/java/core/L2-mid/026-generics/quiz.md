# Quiz: Generics

Trả lời mà không mở lại bài.

1. `List<String>` hơn `List` (raw) ở điểm nào? Lỗi được phát hiện lúc nào trong mỗi trường hợp?
2. Viết chữ ký của phương thức `first` nhận một danh sách kiểu bất kỳ và trả về phần tử đầu.
3. Vì sao `static <T> T max(List<T> a)` không gọi được `compareTo`? Sửa chữ ký.
4. `List<Dog>` có truyền được vào tham số `List<Animal>` không? Đổi tham số thế nào để chỉ **đọc**?
5. Phương thức `copyInto(target)` cần thêm các `Integer` vào `target`. Kiểu của `target` nên là gì?
6. Tìm lỗi: `class Cache<T> { T create() { return new T(); } }`.
7. Đoán kết quả: `new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass()`.
8. Khi nào **không** nên viết generic?

<details><summary>Đáp án gợi ý</summary>

1. Trình biên dịch chặn sai kiểu ngay. Raw type chỉ lộ lỗi lúc chạy, ở nơi đọc ra.
2. `static <T> T first(List<T> items)`.
3. `T` có thể là kiểu không biết so sánh. `static <T extends Comparable<T>> T max(List<T> a)`.
4. Không. `List<? extends Animal>`.
5. `Collection<? super Integer>`.
6. Lúc chạy không còn biết `T` là gì. Truyền vào một `Supplier<T>`.
7. `true`: kiểu tham số đã bị xóa.
8. Khi chỉ có một kiểu cụ thể dùng tới nó.

</details>
