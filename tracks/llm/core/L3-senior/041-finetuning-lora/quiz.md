# Quiz: LoRA

Trả lời mà không mở lại bài.

1. Công ty đổi chính sách đổi trả mỗi tháng. Fine-tune hay RAG? Vì sao?
2. Viết công thức đầu ra của một lớp LoRA.
3. Vì sao `B` khởi tạo bằng 0?
4. Lớp 1000×1000, rank 4. Số tham số huấn luyện?
5. Adapter gồm những gì, và dùng được với mô hình nào?
6. Sau fine-tune, việc mới đạt 100% nhưng khách báo việc cũ hỏng. Đáng lẽ bạn phải có gì?
7. Kết quả sau khi gộp khác lúc đánh giá. Kiểm cái gì?
8. Khi nào fine-tune đáng thử?

<details><summary>Đáp án gợi ý</summary>

1. RAG: sự kiện đổi thì sửa tài liệu, không huấn luyện lại.
2. `W x + (α/r) · B(A x)`.
3. Để lúc bắt đầu mô hình y như gốc.
4. `4×1000 + 1000×4 = 8000`.
5. Các ma trận `A`, `B` (và cấu hình); chỉ đúng mô hình gốc đã huấn luyện cùng.
6. Một bộ eval cho việc cũ, chấm trước và sau. Sai thường gặp: chỉ chấm việc mới.
7. Hệ số `α/r` và việc gộp đúng mô hình gốc.
8. Prompt và RAG đã thử mà eval chưa đạt, và có đủ ví dụ tốt.

</details>
