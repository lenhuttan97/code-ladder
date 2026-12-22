# Quiz: Đọc và ghi tệp

Trả lời mà không mở lại bài.

1. Tạo `Path.of("a.txt")` có tạo ra tệp không?
2. Đếm số dòng của một tệp log 5 GB. Dùng cách nào? Vì sao không dùng `readAllLines`?
3. Viết đoạn thêm một dòng vào **cuối** tệp đã có.
4. try-with-resources bảo đảm điều gì mà `close()` ở cuối phương thức không bảo đảm?
5. Tệp có dữ liệu khi gỡ lỗi nhưng rỗng khi chạy thật. Nghi ngờ đầu tiên?
6. Tệp hiện `trÃ ` thay vì `trà`. Chuyện gì đã xảy ra?
7. `catch (IOException e) { return List.of(); }` khi đọc dữ liệu người dùng nguy hiểm ở đâu?
8. Người dùng tải tệp theo tên họ gửi: `Files.readString(root.resolve(name))`. Lỗ hổng là gì?

<details><summary>Đáp án gợi ý</summary>

1. Không, nó chỉ là địa chỉ.
2. `Files.lines(file)` với `count()`, trong `try (...)`. `readAllLines` nạp cả 5 GB.
3. `Files.writeString(file, "dòng mới\n", StandardOpenOption.APPEND)`.
4. Đóng cả khi có lỗi hoặc `return` giữa chừng, theo đúng thứ tự ngược.
5. Quên đóng (hoặc `flush`) bộ ghi.
6. Ghi bằng UTF-8, đọc bằng bảng mã khác.
7. Lỗi quyền hay lỗi đĩa bị coi là "chưa có dữ liệu", rồi lần lưu sau ghi đè mất dữ liệu thật.
8. `../../` thoát ra ngoài thư mục (path traversal). Chuẩn hóa rồi kiểm tra `startsWith(root)`.

</details>
