# Quiz: Bộ quy tắc cho repo nhóm

Trả lời mà không mở lại bài.

1. Vì sao mỗi luật nên có mặt ở cả tài liệu, hook và máy chủ?
2. Job đổi tên từ `test` thành `unit-tests`. Chuyện gì xảy ra với pull request?
3. Trong `CODEOWNERS`, dòng `*` đứng cuối file. Hậu quả?
4. `permissions: contents: read` bảo vệ khỏi điều gì?
5. Commit file `ruleset.json` vào repo. `main` đã được bảo vệ chưa? Kiểm tra bằng cách nào?
6. Khi nào nên thêm một luật mới?
7. Nhóm 2 người: kể ba luật vẫn nên giữ vì gần như không tốn công.
8. Viết ba dòng đầu cho một `CONTRIBUTING.md` hữu ích.

<details><summary>Đáp án gợi ý</summary>

1. Tài liệu để hiểu, hook để biết sớm, máy chủ để không ai bỏ qua.
2. Check bắt buộc `test` không bao giờ tới, pull request bị treo.
3. Nó thắng mọi dòng trước, nên luật riêng cho `.github/` mất tác dụng.
4. Code chạy trong CI không sửa được repo bằng token.
5. Chưa. Phải nhập vào phần cài đặt; thử đẩy thẳng lên `main`.
6. Khi có sự cố mà luật đó đã có thể ngăn.
7. Cấm force push, cấm xóa nhánh chính, bắt buộc test, quét bí mật.
8. Những việc làm được ngay: bật hook, tạo nhánh từ `main`, mẫu thông điệp commit.

</details>
