# Quiz: Công cụ profile cho JVM

Trả lời mà không mở lại bài.

1. JFR tìm phương thức nóng bằng cách nào? Vì sao chi phí thấp?
2. `hot-methods` cho thấy `HashMap.getNode` chiếm 40%. Bước tiếp theo là gì?
3. Dịch vụ chậm nhưng CPU chỉ 3%. Dùng công cụ nào, tìm gì?
4. Trong thread dump, `cpu=20ms elapsed=60s` nói lên điều gì?
5. `[B` đứng đầu class histogram. Nó là gì và thường đến từ đâu?
6. Đồng nghiệp đo hai cách viết, mỗi cách một lần bằng `nanoTime`, rồi chọn cách nhanh hơn 20%. Nêu hai lý do không tin được.
7. Kể hai rủi ro khi lấy heap dump trên production.
8. Một phương thức chiếm 38% số mẫu. Bỏ hẳn nó thì chương trình nhanh lên bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. Lấy mẫu stack của các thread theo chu kỳ, thay vì ghi từng lần gọi.
2. Xem stack để biết code nào của mình gọi nó, và gọi bao nhiêu lần.
3. `jcmd <pid> Thread.print` vài lần: các thread cùng chờ ở đâu (cơ sở dữ liệu, khóa, mạng).
4. Thread hầu như không tính toán, gần như lúc nào cũng chờ.
5. `byte[]`, thường là nội dung của `String` hoặc bộ đệm đọc ghi.
6. Lần đầu chưa được JIT biên dịch; một lần đo có nhiễu; JIT có thể đã xóa phép tính (hai ý bất kỳ).
7. Tiến trình dừng lúc ghi; file chứa dữ liệu nhạy cảm; tốn nhiều đĩa.
8. Còn 62% thời gian, tức nhanh khoảng 1,6 lần.

</details>
