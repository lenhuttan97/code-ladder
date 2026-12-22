# Quiz: Làm nhanh pipeline

Trả lời mà không mở lại bài.

1. Vì sao commit sau mỗi dòng chậm, kể cả khi mỗi câu `INSERT` rất nhanh?
2. 4990 dòng dữ liệu, 10 280 lần `execute`. Con số này gợi ý điều gì?
3. Pipeline nạp file 10 GB. Vì sao `executemany(sql, list(rows))` nguy hiểm? Viết lại.
4. Bản cũ gặp lỗi ở dòng 3000. Bản mới gặp cùng lỗi. Cơ sở dữ liệu ở hai trường hợp khác nhau thế nào?
5. Chứng minh hai phiên bản cho kết quả giống nhau bằng cách nào, khi thứ tự dòng có thể khác?
6. Đồng nghiệp đề nghị `PRAGMA synchronous = OFF`. Bạn trả lời gì?
7. Bốn tiến trình cùng ghi vào một file SQLite có nhanh gấp bốn không?
8. Báo cáo tối ưu cần những thông tin gì để người khác tin?

<details><summary>Đáp án gợi ý</summary>

1. Mỗi commit phải bảo đảm dữ liệu đã nằm trên đĩa; chi phí đó lặp lại cho từng dòng.
2. Hơn hai truy vấn mỗi dòng: có một truy vấn tra cứu nằm trong vòng lặp.
3. Nó giữ mọi dòng trong bộ nhớ. Truyền generator, hoặc dùng `itertools.batched` để ghi từng lô.
4. Bản cũ giữ lại 2999 dòng đã commit. Bản mới rollback, không có dòng nào.
5. So kết quả đã tổng hợp và sắp xếp (`GROUP BY` kèm `ORDER BY`), thay vì so từng dòng theo thứ tự chèn.
6. Nó đổi an toàn dữ liệu lấy tốc độ. Gộp vào một giao dịch cho lợi ích tương tự mà không có rủi ro đó.
7. Không. SQLite chỉ cho một người ghi tại một thời điểm.
8. Mục tiêu, kích thước dữ liệu, cách đo, số trước và sau, test kết quả giống nhau, thay đổi hành vi.

</details>
