# Quiz: Mảng và enum

1. Viết khai báo cột `scores` là mảng số nguyên, mặc định rỗng.
2. Phần tử đầu tiên của mảng ở vị trí mấy?
3. Hai cách hỏi "mảng có chứa `x` không"? Cách nào dùng được index GIN?
4. `unnest` làm gì? Dùng khi nào?
5. Mảng hay bảng nối: (a) các số điện thoại của khách; (b) sinh viên đăng ký môn học; (c) các nhãn do người dùng gõ tự do?
6. Enum so sánh lớn nhỏ theo gì?
7. **Đoán kết quả.** `SELECT cardinality(ARRAY[1, 2] || 3), (ARRAY[1, 2])[3];`
8. **Tìm lỗi.** `malformed array literal: "[1,2]"`.
9. **Tìm lỗi.** Dự án cần bỏ trạng thái `review` khỏi enum. Vì sao khó? Lẽ ra nên chọn gì?
10. Vì sao mảng chứa `user_id` dễ dẫn tới dữ liệu hỏng?

<details>
<summary>Đáp án gợi ý</summary>

1. `scores int[] NOT NULL DEFAULT '{}'`.
2. 1.
3. `x = ANY (cột)` và `cột @> ARRAY[x]`; cách sau.
4. Biến mảng thành nhiều dòng, để `GROUP BY`, `JOIN`.
5. (a) mảng được; (b) bảng nối; (c) mảng được.
6. Thứ tự khai báo.
7. `3` và `NULL`.
8. Mảng viết bằng `{1,2}`.
9. Không xóa được giá trị enum; phải tạo kiểu mới và đổi cột. `CHECK` dễ sửa hơn.
10. Không có khóa ngoại, nên người dùng bị xóa mà mã vẫn nằm trong mảng.

</details>
