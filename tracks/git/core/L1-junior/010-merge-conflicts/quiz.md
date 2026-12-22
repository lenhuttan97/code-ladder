# Quiz: Xung đột

1. Khi nào Git báo xung đột? Khi nào tự ghép?
2. Trong khối dấu, phần trên và phần dưới `=======` là của ai?
3. Kể bốn bước xử lý. Bước nào hay bị bỏ qua nhất?
4. `git add` sau khi sửa có ý nghĩa gì với Git?
5. `git merge --abort` làm gì? Có mất commit nào không?
6. Bản gốc `Tổng: 10`. `main` sửa thành `Tổng cộng: 10`, nhánh sửa thành `Tổng: 12`. Viết dòng kết hợp hợp lý.
7. **Tìm lỗi.** Chương trình báo lỗi cú pháp ngay sau khi gộp, ở một dòng toàn dấu `=`. Chuyện gì đã xảy ra?
8. Cho ví dụ gộp không xung đột mà chương trình vẫn hỏng.
9. `--ours` và `--theirs` rủi ro ở điểm nào?
10. Làm gì để ít gặp xung đột hơn? Nêu hai cách.

<details>
<summary>Đáp án gợi ý</summary>

1. Hai bên sửa cùng một chỗ (hoặc sát nhau), hay một bên sửa một bên xóa. Khác chỗ thì tự ghép.
2. Trên: nhánh đang đứng (`HEAD`). Dưới: nhánh được gộp vào.
3. Xem file nào; sửa và xóa dấu; chạy thử; `add` và `commit`. Hay bỏ qua: chạy thử.
4. Đánh dấu file đã xử lý xong; Git không kiểm tra nội dung.
5. Quay về trước khi gộp. Không mất commit nào.
6. `Tổng cộng: 12`.
7. Còn sót dấu xung đột trong file đã commit.
8. Một bên đổi tên hàm, bên kia thêm chỗ gọi tên cũ ở file khác.
9. Lấy cả file một bên, bỏ luôn những thay đổi không xung đột của bên kia trong file đó.
10. Nhánh ngắn ngày, cập nhật `main` thường xuyên, chia file nhỏ, báo nhau khi sửa cùng chỗ.

</details>
