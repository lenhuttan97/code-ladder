# Quiz: Tối ưu có bằng chứng

Trả lời mà không mở lại bài.

1. Kể năm bước của quy trình tối ưu.
2. Vì sao chỉ sửa một chỗ mỗi vòng?
3. Một phần chiếm 40% thời gian. Dù làm nó nhanh vô hạn, chương trình nhanh tối đa gấp mấy?
4. Vòng 1, `parse` chiếm 10%. Vòng 3 nó chiếm hơn nửa dù không ai sửa nó. Giải thích.
5. Tìm chỗ chậm: `result = result + [x]` trong vòng lặp n lần. Độ phức tạp là gì? Sửa thế nào?
6. Khi nào thêm `@cache` làm chương trình sai?
7. Bản mới nhanh gấp 20 lần. Bạn cần gì nữa trước khi thay bản cũ?
8. Mục tiêu 50 ms, đang ở 19 ms, còn ý tưởng xuống 5 ms nhưng code kém chặt hơn. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Đặt mục tiêu, giữ bản cũ làm chuẩn, profile, sửa một chỗ rồi đo, lặp lại tới khi đạt.
2. Để biết thay đổi nào có tác dụng và thay đổi nào gây lỗi.
3. 1 ÷ 0,6 ≈ 1,67 lần.
4. Các phần khác đã nhanh lên nên tổng nhỏ đi, tỷ lệ của `parse` tăng dù thời gian của nó giữ nguyên.
5. O(n²), vì mỗi vòng chép cả list. Dùng `append` hoặc `extend`.
6. Khi kết quả phụ thuộc vào thứ khác ngoài tham số: biến toàn cục, thời gian, cơ sở dữ liệu.
7. Test chứng minh kết quả giống bản cũ trên nhiều dữ liệu, và số đo với dữ liệu cỡ thật.
8. Dừng. Mục tiêu đã đạt; ghi ý tưởng lại cho lúc cần.

</details>
