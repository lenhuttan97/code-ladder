# Quiz: Tìm kiếm ngữ nghĩa với pgvector

Trả lời mà không mở lại bài.

1. `<=>` trả về gì? Hai vector cùng hướng thì giá trị là bao nhiêu?
2. Viết câu SQL lấy 5 tài liệu gần nhất với tham số `q`.
3. Câu `ORDER BY embedding <=> q DESC LIMIT 3` trả về gì?
4. Index được tạo bằng `vector_cosine_ops`. Nêu hai cách viết `ORDER BY` khiến nó không được dùng.
5. Vì sao truy vấn có HNSW có thể trả kết quả khác truy vấn không có index?
6. Khi nào tìm theo từ khóa vẫn đáng giữ cạnh tìm theo vector?
7. Cột `vector(384)` nhận một vector 768 chiều thì sao? Còn vector 384 chiều của một mô hình khác?
8. Cấu hình full-text `simple` làm gì với câu tiếng Việt?

<details><summary>Đáp án gợi ý</summary>

1. Khoảng cách cosine, bằng 1 trừ cosine similarity. Cùng hướng là 0. Sai hay gặp: trả lời 1.
2. `SELECT content FROM docs ORDER BY embedding <=> %(q)s::vector LIMIT 5`.
3. Ba tài liệu xa nhất.
4. Dùng toán tử khác (`<->`, `<#>`), hoặc sắp theo `1 - (...)` giảm dần.
5. HNSW tìm gần đúng, có thể bỏ sót.
6. Mã lỗi, mã sản phẩm, tên riêng: cần khớp đúng chữ.
7. 768 chiều: báo lỗi. Cùng 384 chiều: nhận, nhưng khoảng cách vô nghĩa.
8. Tách theo khoảng trắng và dấu câu, đổi chữ thường; không hiểu từ ghép hay từ dừng.

</details>
