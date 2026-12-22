# Quiz: Case study tối ưu

Trả lời mà không mở lại bài.

1. Kể năm bước của vòng lặp tối ưu.
2. Bản gốc có ba `replaceAll` mỗi dòng và một `contains`. Vì sao sửa `contains` trước?
3. `String.replaceAll` trong vòng lặp có chi phí ẩn nào? Nêu hai cách sửa.
4. Đo cùng một phiên bản hai lần ra 114 ms và 104 ms. Con số này dùng để làm gì?
5. Vì sao test hiệu năng dùng ngưỡng rộng như "nhanh gấp 3" dù đo được gấp 24?
6. Sau vòng 2, phương thức nóng nhất chiếm 29%, các phần khác rải đều. Bạn làm gì?
7. Bản nhanh dùng `split` xử lý dòng hỏng khác bản cũ. Đây là chuyện hiệu năng hay chuyện khác? Cần làm gì?
8. Một đồng nghiệp đề nghị `parallelStream` ngay từ đầu. Phản biện bằng hai ý.

<details><summary>Đáp án gợi ý</summary>

1. Đặt mục tiêu, viết test so với bản gốc, profile, sửa một chỗ rồi đo, lặp lại tới khi đạt.
2. Profile cho thấy `contains` chiếm 89%.
3. Biên dịch lại biểu thức ở mỗi lần gọi. Dùng `static final Pattern`, hoặc `split`/`indexOf` khi định dạng cố định.
4. Mức nhiễu: cải thiện dưới khoảng 10% chưa đáng tin.
5. Máy CI bận làm số đo dao động; ngưỡng sát gây lỗi giả.
6. Kiểm tra mục tiêu. Đã đạt thì dừng.
7. Là thay đổi hành vi. Quyết định cách xử lý dòng hỏng, viết test, nêu trong mô tả thay đổi.
8. Thuật toán O(n²) vẫn còn; cấu trúc dữ liệu không an toàn giữa các thread. Song song nhiều nhất cũng chỉ chia theo số nhân.

</details>
