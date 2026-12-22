# Quiz: Ước lượng dung lượng

Trả lời mà không mở lại bài. Được dùng giấy bút.

1. 5 triệu lượt ghi mỗi ngày, hệ số cao điểm 8. Khoảng bao nhiêu lượt mỗi giây lúc cao điểm?
2. Viết lại công thức tính tổng dung lượng từ số hàng.
3. Vì sao phải chia cho độ đầy trang?
4. 2000 truy vấn mỗi giây, mỗi truy vấn 10 ms. Bao nhiêu truy vấn chạy cùng lúc? Nếu truy vấn chậm đi thành 100 ms thì sao?
5. Bảng 100 GB, index 40 GB, một bản chính, một bản sao đọc, 5 bản sao lưu đầy đủ. Tổng cộng bao nhiêu?
6. Trung bình cả ngày là 21 lượt/s. Vì sao con số này có thể gây sập hệ thống?
7. Bạn đo được 77 byte mỗi hàng trên SQLite. Vì sao không dùng số đó cho PostgreSQL?
8. Đồng nghiệp đặt pool 500 kết nối "cho chắc", trong khi tính ra chỉ 6 kết nối bận. Bạn góp ý gì?
9. Sửa câu sau cho đáng tin hơn: "Ba năm nữa cần 698 GB."

<details><summary>Đáp án gợi ý</summary>

1. Khoảng 5 000 000 ÷ 100 000 × 8 = 400/s. Tính kỹ là 463/s; cả hai đều được.
2. (số hàng × byte mỗi hàng + tổng các index) ÷ độ đầy trang × số bản, gồm bản sao và bản sao lưu.
3. Trang thường không đầy, vì tách trang và xóa hàng để lại chỗ trống.
4. 20; thành 200. Truy vấn chậm đi 10 lần thì số kết nối cần cũng tăng 10 lần, nên pool cạn.
5. 140 GB × 7 = 980 GB, trước khi nén bản sao lưu. Sai thường gặp: quên index hoặc quên bản sao.
6. Tải dồn vào giờ cao điểm. Một giờ có thể gấp 20 lần trung bình.
7. Cách lưu khác nhau: PostgreSQL có phần đầu 23 byte mỗi hàng, căn lề, và phiên bản hàng cũ.
8. Mỗi kết nối tốn bộ nhớ, nhiều truy vấn đồng thời tranh CPU. Đặt 2–3 lần số tính được rồi đo.
9. "Khoảng 700 GB, giả định 200 000 đơn/ngày, 200 byte/hàng, 2 bản chạy, 7 bản sao lưu chưa nén."

</details>
