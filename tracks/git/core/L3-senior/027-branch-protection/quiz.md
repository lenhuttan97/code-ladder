# Quiz: Bảo vệ nhánh

Trả lời mà không mở lại bài.

1. Vì sao `--no-verify` không vượt qua được bảo vệ nhánh?
2. Kể bốn luật tối thiểu cho `main` và thứ mỗi luật chặn.
3. Duyệt ở commit A, tác giả đẩy thêm commit B rồi gộp. Luật nào ngăn việc này?
4. Hai pull request đều xanh, gộp xong thì `main` đỏ. Cho một ví dụ, và nêu cách phòng.
5. Pull request chờ mãi ở "Expected — waiting for status". Kể hai nguyên nhân.
6. Ruleset có `enforcement: "evaluate"`. Force push vào `main` có bị chặn không?
7. Vì sao thư mục `.github/` cần có người phụ trách riêng?
8. Merge queue giải quyết vấn đề gì của luật "nhánh phải cập nhật với main"?

<details><summary>Đáp án gợi ý</summary>

1. Luật chạy ở máy chủ; cờ đó chỉ tắt hook trên máy bạn.
2. Cấm xóa và force push (mất lịch sử); cần duyệt (code không ai xem); hủy duyệt cũ (chèn code sau khi duyệt); cần check đạt (code hỏng).
3. `dismiss_stale_reviews_on_push`.
4. Một bên đổi tên hàm, bên kia gọi tên cũ. Test trên kết quả gộp: bắt cập nhật nhánh hoặc dùng merge queue.
5. Tên check không trùng tên job; workflow bị lọc `paths` nên không chạy.
6. Không, chỉ ghi nhận.
7. Sửa được workflow là vô hiệu hóa được check.
8. Mọi người không phải tự cập nhật nhánh lặp đi lặp lại; máy chủ xếp hàng và test kết quả gộp.

</details>
