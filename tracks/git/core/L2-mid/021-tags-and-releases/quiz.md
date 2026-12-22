# Quiz: Tag và release

Trả lời mà không mở lại bài.

1. Tag khác nhánh ở điểm nào?
2. Tag có chú thích lưu thêm những gì so với tag nhẹ?
3. Bản hiện tại là `3.1.7`. Số tiếp theo khi (a) thêm tính năng; (b) xóa một hàm công khai; (c) sửa lỗi?
4. Bạn tạo tag rồi `git push`, nhưng GitHub không có tag. Vì sao?
5. `v2.0.0-5-gab12cd3` nghĩa là gì?
6. Phát hiện `v1.2.0` đã phát hành thiếu một file. Dời tag sang commit mới có ổn không? Nên làm gì?
7. Viết lệnh liệt kê commit giữa `v1.1.0` và `v1.2.0`.
8. Vì sao nhánh sửa gấp nên mọc từ tag chứ không từ `main`?

<details><summary>Đáp án gợi ý</summary>

1. Nhánh di chuyển theo commit mới; tag đứng yên.
2. Người tạo, ngày, lời nhắn (và chữ ký nếu có).
3. (a) `3.2.0`; (b) `4.0.0`; (c) `3.1.8`.
4. Tag không được đẩy kèm. `git push origin <tag>` hoặc `--follow-tags`.
5. 5 commit sau `v2.0.0`, đang ở commit `ab12cd3`.
6. Không: người đã tải có bản khác. Phát hành `v1.2.1`.
7. `git log --oneline v1.1.0..v1.2.0`.
8. `main` có thay đổi chưa phát hành; bản vá chỉ được chứa bản sửa.

</details>
