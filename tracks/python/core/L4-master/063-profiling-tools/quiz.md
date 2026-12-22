# Quiz: Công cụ profile

Trả lời mà không mở lại bài.

1. Ghép công cụ với câu hỏi: "dòng nào giữ nhiều bộ nhớ", "hàm nào chậm", "hai cách viết này cái nào nhanh", "tiến trình đang chạy ở máy chủ kẹt ở đâu".
2. `tottime` khác `cumtime` thế nào? Hàm `main` thường có cột nào lớn, cột nào nhỏ?
3. Hàm được gọi 10 000 lần, mỗi lần chạy một truy vấn SQL. Profile gợi ý lỗi gì?
4. Vì sao `cProfile` làm hàm nhỏ trông chậm hơn thực tế?
5. Bộ lấy mẫu không cho biết điều gì mà `cProfile` cho biết? Đổi lại được gì?
6. Thời gian đồng hồ 3 s, thời gian CPU 0,1 s. Chương trình đang làm gì? Bạn tìm ở đâu?
7. Vì sao lấy giá trị nhỏ nhất khi dùng `timeit`?
8. Hàm chiếm 5% thời gian. Làm nó nhanh gấp 100 lần thì chương trình nhanh hơn khoảng bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. `tracemalloc`; `cProfile`; `timeit`; bộ lấy mẫu (`profiling.sampling` từ 3.15, hoặc `py-spy`).
2. `tottime` chỉ tính trong hàm đó, `cumtime` gồm cả hàm con. `main`: `cumtime` lớn, `tottime` nhỏ.
3. Truy vấn trong vòng lặp (N+1). Gộp thành một truy vấn.
4. Chi phí ghi được cộng vào mỗi lần gọi, chiếm tỷ lệ lớn khi bản thân hàm rất ngắn.
5. Số lần gọi chính xác. Đổi lại gần như không làm chậm và gắn được vào tiến trình thật.
6. Đang chờ: mạng, đĩa, cơ sở dữ liệu, khóa. Sai thường gặp: đi tối ưu phần tính toán.
7. Nhiễu chỉ làm chậm thêm, nên giá trị nhỏ nhất gần chi phí thật nhất.
8. Khoảng 5%.

</details>
