# Quiz: GitHub Actions

Trả lời mà không mở lại bài.

1. Xếp từ lớn tới nhỏ: step, workflow, job. Mỗi thứ là gì?
2. Vì sao gần như workflow nào cũng bắt đầu bằng `actions/checkout`?
3. GitHub quyết định một bước xanh hay đỏ dựa vào đâu?
4. Viết phần `on` để chạy khi có pull request và khi `main` có commit mới.
5. `python-version: 3.10` gây lỗi gì? Sửa.
6. Test đỏ trên GitHub nhưng xanh trên máy bạn. Nêu ba nguyên nhân có thể.
7. Vì sao nên đặt `permissions: contents: read`?
8. Đồng nghiệp ghi khóa API thẳng vào file `.yml` trong repo riêng tư. Khuyên gì?

<details><summary>Đáp án gợi ý</summary>

1. Workflow (một file), job (một máy ảo), step (một lệnh hoặc action).
2. Máy ảo trống, chưa có code của repo.
3. Mã thoát của lệnh.
4. `on:` với `pull_request:` và `push: branches: [main]`.
5. YAML đọc thành số `3.1`. Viết `"3.10"`.
6. Khác phiên bản; quên commit một file; phụ thuộc vào thứ chỉ có trên máy bạn (biến môi trường, múi giờ, dịch vụ đang chạy).
7. Giới hạn thiệt hại nếu một bước bị lợi dụng.
8. Khóa nằm trong lịch sử Git mãi mãi. Thu hồi khóa đó, tạo khóa mới, lưu vào Secrets.

</details>
