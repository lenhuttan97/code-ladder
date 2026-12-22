# Quiz: Bộ xử lý dữ liệu

Trả lời mà không mở lại bài.

1. Vì sao kiểm tra số lượng dương nằm trong constructor của `Sale`?
2. `parse` nhận `Function<String, T>`. Điều đó cho phép làm gì mà không sửa `parse`?
3. Viết lời gọi `totalBy` để có tổng theo sản phẩm.
4. Vì sao chỉ bắt `IllegalArgumentException` mà không bắt `Exception`?
5. `(long) (quantity * price)` sai ở đâu?
6. "Sản phẩm có tổng trên 1 triệu" và "các đơn trên 1 triệu, gom theo sản phẩm" khác nhau thế nào khi viết bằng stream?
7. `largest` trả về `Optional<Sale>`. Khi nào nó rỗng?
8. Dòng `2026-01-01,a,b,1,` (thiếu giá). `split(",")` và `split(",", -1)` cho mấy cột?

<details><summary>Đáp án gợi ý</summary>

1. Không thể tồn tại một `Sale` sai, nên các phương thức khác không phải kiểm tra lại.
2. Đọc loại dữ liệu khác, chỉ cần viết hàm chuyển một dòng.
3. `totalBy(sales, Sale::product)`.
4. Đó là lỗi dữ liệu đã lường trước. Bắt hết sẽ giấu luôn bug trong code.
5. Phép nhân tràn ở kiểu `int` trước khi ép. Viết `(long) quantity * price`.
6. Cái đầu gom rồi lọc trên tổng; cái sau lọc từng đơn rồi mới gom.
7. Khi danh sách không có đơn nào.
8. 4 và 5.

</details>
