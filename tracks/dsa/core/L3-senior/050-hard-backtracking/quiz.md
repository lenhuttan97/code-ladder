# Quiz: Quay lui (Hard)

Trả lời mà không mở lại bài.

1. Nêu ba cách làm cây tìm kiếm nhỏ lại.
2. Hai ô (1, 4) và (3, 2) có cùng đường chéo không? Tính bằng con số nào?
3. Vì sao N-Queens đi theo từng hàng, không cần kiểm tra trùng hàng?
4. Trong Sudoku, vì sao chọn ô có ít khả năng nhất trước?
5. N-Queens tìm mọi lời giải, Sudoku tìm một. Hàm đệ quy khác nhau ở đâu?
6. Tìm lỗi: `result.append(queens)`.
7. Bài 698: hai nhóm đang có tổng bằng nhau. Vì sao chỉ thử đặt số tiếp theo vào một nhóm?
8. Code quay lui đúng nhưng quá thời gian. Bạn kiểm tra gì đầu tiên?

<details><summary>Đáp án gợi ý</summary>

1. Kiểm tra sớm, chọn chỗ khó trước, bỏ nhánh đối xứng.
2. Có: 1 + 4 = 3 + 2 = 5, cùng đường chéo ngược. Hiệu `row - column` thì khác nhau.
3. Mỗi hàng đặt đúng một quân theo cách đi.
4. Ô ít khả năng cho ít nhánh con, và nhánh sai lộ sớm.
5. Sudoku trả `True`/`False` và dừng ngay khi thành công, không gỡ số đã điền. N-Queens ghi lại rồi tiếp tục thử.
6. Lưu tham chiếu tới danh sách đang sửa; các lần `pop` sau làm nó rỗng. Lưu bản sao.
7. Hai nhánh cho cùng tập kết quả, chỉ đổi tên nhóm.
8. Có thể phát hiện nhánh sai sớm hơn không, và phép kiểm tra có O(1) không.

</details>
