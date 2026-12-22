# Quiz: Đo hiệu năng

Trả lời mà không mở lại bài.

1. Bốn bước của quy trình tối ưu là gì?
2. CPU 5%, request mất 2 giây. CPU profile có giúp không? Đo gì thay thế?
3. Self time và total time khác nhau thế nào? Hàm `main` thường có số nào cao?
4. Dữ liệu gấp đôi, thời gian gấp bốn. Nghi ngờ điều gì trong code?
5. 100 số đo: 98 cái 10 ms, 2 cái 2000 ms. Trung bình khoảng bao nhiêu? p95 và p99?
6. Vì sao phải chạy khởi động trước khi đo?
7. Phép đo cho kết quả 0 ms với một triệu vòng lặp. Chuyện gì có thể đã xảy ra?
8. Hàm A chiếm 60%, hàm B chiếm 3%. B dễ sửa hơn. Sửa cái nào, vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Đo, tìm chỗ tốn nhất, sửa một thứ, đo lại.
2. Không, vì đang chờ. Đo từng bước bằng `performance.measure` hoặc trace: truy vấn, gọi ngoài, chờ kết nối.
3. Self là của riêng hàm; total gồm cả hàm được gọi. `main` có total cao, self thấp.
4. Vòng lặp lồng nhau, tìm tuyến tính trong vòng lặp.
5. Khoảng 50 ms. p95 là 10 ms, p99 là 2000 ms.
6. V8 tối ưu hàm sau nhiều lần chạy; lần đầu không đại diện.
7. V8 bỏ phép tính vì kết quả không được dùng.
8. A. B nhanh gấp đôi cũng chỉ bớt 1,5%.

</details>
