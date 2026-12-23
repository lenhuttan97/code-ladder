# Quiz: dịch vụ cấu hình

Trả lời mà không mở lại bài.

1. Tham số `List<ConfigSource>` nhận những gì?
2. Cái gì quyết định thứ tự trong danh sách?
3. Muốn thêm nguồn đọc file, sửa lớp nào?
4. `set` cùng giá trị hai lần phát mấy sự kiện? Vì sao nên vậy?
5. Vì sao dùng `ConcurrentHashMap`?
6. Không có nguồn nào được đăng ký. Context có khởi động không?
7. Khóa `page-size` là chữ. Nên phát hiện lúc nào?
8. Nhật ký thay đổi của `db.password` cần gì?

<details><summary>Đáp án gợi ý</summary>

1. Mọi bean implement `ConfigSource`.
2. `@Order`. Sai thường gặp: thứ tự đăng ký.
3. Không sửa; thêm một lớp mới.
4. Một; không đổi thì không có gì để báo.
5. Singleton bị nhiều luồng dùng chung.
6. Có, danh sách rỗng. Sai thường gặp: không.
7. Lúc khởi động.
8. Che giá trị.

</details>
