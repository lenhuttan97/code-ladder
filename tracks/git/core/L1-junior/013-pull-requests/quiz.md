# Quiz: Pull request

1. Pull request là tính năng của Git hay của GitHub? Nó đề nghị điều gì?
2. `-u` trong `git push -u origin x` để làm gì?
3. Mô tả PR cần trả lời ba câu hỏi nào?
4. Người review yêu cầu sửa. Bạn làm gì, có mở PR mới không?
5. Ba lựa chọn của người review là gì?
6. `Closes #12` có tác dụng lúc nào?
7. PR hiện thay đổi bằng phép so nào? Vì sao không dùng hai chấm?
8. **Tìm lỗi.** PR sửa một dòng mà hiện 14 commit lạ. Nguyên nhân thường gặp?
9. **Tìm lỗi.** `git branch -d x` báo chưa gộp dù PR đã gộp trên GitHub. Hai khả năng?
10. Viết một nhận xét review lịch sự cho đoạn code lặp lại ba lần cùng một phép tính.

<details>
<summary>Đáp án gợi ý</summary>

1. GitHub. Đề nghị gộp một nhánh vào nhánh khác và mời xem.
2. Gắn nhánh ở máy với nhánh trên máy chủ, sau đó chỉ cần `git push`, `git pull`.
3. Đổi gì, vì sao, kiểm tra thế nào.
4. Commit thêm trên cùng nhánh rồi `git push`; không mở PR mới.
5. Comment, Approve, Request changes.
6. Khi PR được gộp vào nhánh mặc định.
7. Ba chấm: từ chỗ tách nhánh. Hai chấm lẫn cả thay đổi của `main`.
8. Nhánh được tạo từ nhánh khác, không phải `main` mới nhất.
9. Chưa `git pull` về `main`; hoặc PR được gộp kiểu squash nên commit khác đi.
10. Ví dụ: "Phép tính thuế này xuất hiện ở 3 chỗ. Mình gợi ý tách thành một hàm để sau này đổi thuế chỉ sửa một nơi. Bạn thấy sao?"

</details>
