# Quiz: Stack và tìm nhị phân (Hard)

Trả lời mà không mở lại bài.

1. Trong bài 84, với mỗi cột cần biết hai vị trí nào?
2. Một cột bị lấy khỏi stack. Biên phải của nó ở đâu, biên trái ở đâu?
3. Chạy `largest_rectangle([2, 4, 3])` bằng tay. Ghi mỗi lần lấy ra và diện tích.
4. Bỏ cột cao 0 ở cuối thì mảng nào cho kết quả 0?
5. Đổi bài 85 thành bài 84 thế nào? Độ phức tạp là bao nhiêu?
6. Bài 4: điều kiện nào cho biết chỗ cắt đã đúng?
7. Vì sao tìm trên mảng ngắn hơn? Chuyện gì xảy ra với `from_b` nếu tìm trên mảng dài?
8. Trung bình của hai median có phải median chung không? Đưa phản ví dụ.
9. Bài 410 tìm nhị phân trên miền nào? Điều gì bảo đảm tìm nhị phân dùng được?

<details><summary>Đáp án gợi ý</summary>

1. Cột thấp hơn gần nhất bên trái và bên phải.
2. Phải: cột đang xét. Trái: đỉnh mới của stack sau khi lấy ra, hoặc -1 nếu rỗng.
3. Xét 3: lấy cột cao 4, rộng 1, được 4. Kết thúc: lấy cột cao 3, rộng 2, được 6; lấy cột cao 2, rộng 3, được 6. Đáp án 6.
4. Mảng tăng nghiêm ngặt, như `[1, 2, 3]`: không cột nào bị lấy ra.
5. Mỗi hàng là mặt đất, chiều cao là số `1` liên tiếp phía trên. O(rows × columns).
6. Phần tử cuối bên trái của `a` không lớn hơn phần tử đầu bên phải của `b`, và ngược lại.
7. Ít bước hơn, và `from_b` luôn hợp lệ. Trên mảng dài, `from_b` có thể âm.
8. Không. `[1, 2, 3]` và `[10]`: trung bình là 6, median chung là 2.5.
9. Trên giá trị đáp án, từ số lớn nhất tới tổng cả mảng. Giới hạn tăng thì số đoạn cần không tăng.

</details>
