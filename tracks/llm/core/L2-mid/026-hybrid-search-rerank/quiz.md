# Quiz: Hybrid search và rerank

Trả lời mà không mở lại bài.

1. BM25 cho một từ hiếm nặng ký hơn hay nhẹ hơn từ phổ biến? Vì sao?
2. Tài liệu đứng hạng 1 ở danh sách A, không có trong B. Tài liệu khác đứng hạng 3 ở cả hai. Với `k = 60`, cái nào xếp trên?
3. Vì sao RRF không cộng điểm gốc?
4. Cross-encoder khác bi-encoder ở đầu vào thế nào? Vì sao không dùng nó để tìm trong một triệu tài liệu?
5. Đáp án đứng hạng 15, bạn rerank 10 ứng viên. Nó lên được đầu không?
6. Đồng nghiệp bảo "cứ bật hybrid là tốt hơn". Bạn làm gì?
7. Cộng BM25 với cosine rồi thấy kết quả giống hệt BM25. Vì sao?
8. MRR trung bình tăng sau khi thêm reranker. Còn nên xem gì?

<details><summary>Đáp án gợi ý</summary>

1. Nặng hơn: nó phân biệt tài liệu tốt hơn.
2. Tài liệu hạng 3 ở cả hai: 2/63 ≈ 0.0317 lớn hơn 1/61 ≈ 0.0164.
3. Hai thang điểm khác nhau; thứ hạng thì so được.
4. Nhận cả cặp. Phải chạy model một lần cho mỗi tài liệu với mỗi câu hỏi.
5. Không, nó không nằm trong danh sách được xếp lại.
6. Đo vector, BM25, hybrid trên bộ câu hỏi có đáp án.
7. Cosine dao động rất hẹp nên không đổi được thứ tự.
8. Những câu bị tệ đi, recall của bước tìm, và thời gian.

</details>
