# Quiz: Mini-project hỏi đáp tài liệu

Trả lời mà không mở lại bài.

1. Kể hai luồng của công cụ và khi nào mỗi luồng chạy.
2. `sync` biết một đoạn đã đổi bằng cách nào?
3. Bạn xóa một file `.md`. Sau `sync`, bảng ra sao? Nếu không `sync` thì sao?
4. Câu trả lời sai nhưng trích đúng số và đoạn có thật. Bạn xem gì trước?
5. recall@3 là 11/12, recall@5 là 12/12. Đổi `k` từ 3 lên 5 được gì và mất gì?
6. Bộ đánh giá vì sao cần câu mà tài liệu không nói tới?
7. Đoạn đúng đứng đầu mà mô hình vẫn từ chối. Lỗi ở bước nào?
8. Sau khi sửa lời dặn, số câu đúng tăng từ 10 lên 11. Còn phải kiểm tra gì?

<details><summary>Đáp án gợi ý</summary>

1. Nạp (chia đoạn, embedding, ghi bảng) khi tài liệu đổi; trả lời (tìm, prompt, mô hình, kiểm tra) mỗi câu hỏi.
2. So mã băm của nội dung với mã băm đã lưu.
3. Đoạn bị xóa. Không sync thì vẫn trả lời theo đoạn cũ.
4. Đoạn đúng có nằm trong những đoạn được gửi không.
5. Tìm thêm được một nguồn; prompt dài hơn, tốn hơn, thêm đoạn gây nhiễu.
6. Để đo việc bịa và từ chối.
7. Bước sinh câu trả lời.
8. Câu nào trước đúng nay sai (regressions), và nhóm câu ngoài phạm vi.

</details>
