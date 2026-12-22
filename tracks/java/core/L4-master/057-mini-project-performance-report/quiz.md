# Quiz: Báo cáo tối ưu

Trả lời mà không mở lại bài.

1. Đo được 10 ms, 40 ms, 160 ms ở n, 2n, 4n. Độ phức tạp là gì?
2. Vì sao từ 2000 lên 4000 thời gian chưa tăng gấp bốn dù thuật toán có phần O(n²)?
3. `csv += line` trong vòng lặp tốn bao nhiêu? Vì sao?
4. Vì sao bản nhanh dùng `LinkedHashSet` mà không dùng `HashSet`?
5. Đổi `%n` thành `\n` có phải là tối ưu vô hại không?
6. Kể các mục mà một báo cáo hiệu năng cần có để người khác lặp lại được.
7. Bạn thử một thay đổi và nó không giúp gì. Có ghi vào báo cáo không?
8. Số đo tới 8000 phần tử. Bạn viết gì về trường hợp 10 triệu?

<details><summary>Đáp án gợi ý</summary>

1. O(n²): gấp đôi dữ liệu thì thời gian gấp bốn.
2. Phần tuyến tính có hằng số lớn còn chiếm ưu thế khi n nhỏ.
3. O(n²) theo tổng số ký tự, vì mỗi lần tạo chuỗi mới và chép lại toàn bộ phần đã có.
4. Để giữ thứ tự xuất hiện của hóa đơn; `HashSet` không giữ thứ tự.
5. Không. `%n` theo hệ điều hành, nên output trên Windows sẽ đổi.
6. Mục tiêu, môi trường và lệnh chạy, dữ liệu, số trước và sau, mức nhiễu, bằng chứng profile, test, phần chưa làm.
7. Có, một dòng, để người sau không thử lại.
8. Chưa đo. Nói rõ khoảng đã đo và rủi ro về bộ nhớ, đề xuất ghi theo luồng.

</details>
