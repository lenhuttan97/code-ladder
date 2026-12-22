# Quiz: Kiến trúc JVM

Trả lời mà không mở lại bài.

1. Nêu ba phần của JVM và việc của mỗi phần.
2. Nạp class khác khởi tạo class thế nào? Việc nào chạy khối `static`?
3. `static final String NAME = "shop"` được đọc từ class khác. Khối `static` có chạy không? Vì sao?
4. Phương thức nhận một `List`, gọi `list.add("x")` rồi `list = new ArrayList<>()`. Người gọi thấy gì?
5. Log có `NoClassDefFoundError: Could not initialize class Config`. Bạn tìm gì tiếp theo?
6. Viết trạng thái ngăn tính toán sau từng lệnh của `iload_0, iload_1, imul, iconst_5, iadd` với tham số 4 và 2.
7. `StackOverflowError` trong khi heap còn 90% trống. Giải thích.
8. Lần gọi đầu 46 micro giây, lần thứ 200 là 2 micro giây. Điều gì đã xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Class loader: tìm và nạp class. Vùng nhớ: heap, stack, metaspace. Bộ thực thi: thông dịch và biên dịch JIT.
2. Nạp là đọc file `.class`. Khởi tạo là gán trường static và chạy khối `static`, xảy ra ở lần dùng thật đầu tiên.
3. Không. Giá trị đã được chép vào nơi dùng lúc biên dịch.
4. Thấy phần tử `"x"`. Phép gán chỉ đổi bản sao tham chiếu của phương thức.
5. Lần lỗi đầu tiên của class đó: `ExceptionInInitializerError` và nguyên nhân bên trong.
6. `4`; `4, 2`; `8`; `8, 5`; `13`.
7. Stack của thread có giới hạn riêng. Quá nhiều frame, thường do đệ quy không dừng.
8. JIT đã biên dịch phương thức nóng thành mã máy.

</details>
