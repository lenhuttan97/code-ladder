# Quiz: Bytecode và trình thông dịch

Trả lời mà không mở lại bài.

1. Từ file `.py` tới lúc chạy có những bước nào?
2. Viết trạng thái stack sau từng lệnh khi tính `a - b * 2` với `a = 9`, `b = 4`.
3. Một frame giữ những gì? Traceback liên quan thế nào tới frame?
4. Hàm có `print(x)` ở dòng 1 và `x = 1` ở dòng 2, module có `x = 5`. Kết quả là gì và vì sao?
5. Vì sao đọc biến cục bộ nhanh hơn đọc biến toàn cục?
6. `counter += 1` gồm những việc gì ở mức bytecode? Hậu quả khi có hai thread?
7. Có nên thay `24 * 3600` bằng `86400` để chạy nhanh hơn không?
8. Đồng nghiệp muốn dùng số lệnh bytecode để chọn cách viết nhanh hơn. Bạn góp ý gì?

<details><summary>Đáp án gợi ý</summary>

1. Phân tích cú pháp, biên dịch thành bytecode (module có thể lấy từ `__pycache__`), rồi vòng lặp đánh giá chạy từng lệnh.
2. `9`; `9, 4`; `9, 4, 2`; `9, 8`; `1`.
3. Biến cục bộ, stack, vị trí lệnh, tham chiếu tới frame gọi nó. Traceback là chuỗi các frame lúc có lỗi.
4. `UnboundLocalError`. Có phép gán trong hàm nên `x` là biến cục bộ của cả hàm. Sai thường gặp: nghĩ dòng 1 in ra 5.
5. Biến cục bộ đọc theo số thứ tự trong frame; biến toàn cục phải tra theo tên.
6. Đọc, cộng, ghi. Hai thread có thể cùng đọc một giá trị cũ, làm mất một lần tăng.
7. Không. Trình biên dịch đã tính sẵn; giữ cách viết dễ đọc.
8. Mỗi lệnh có chi phí rất khác nhau. Hãy đo bằng `timeit` trên dữ liệu thật.

</details>
