# Quiz: Quy hoạch động 2 chiều

Trả lời mà không mở lại bài.

1. Bốn câu hỏi cần trả lời trước khi viết code DP là gì?
2. Viết thành câu: `table[i][j]` trong bài 1143 nghĩa là gì? Vì sao chữ tương ứng là `a[i - 1]`?
3. Lập bảng LCS cho `"ab"` và `"ba"`. Đáp án là bao nhiêu?
4. Bài 72: ba ô lân cận ứng với ba thao tác nào?
5. Biên `table[i][0]` của bài 72 bằng bao nhiêu, và vì sao?
6. Số tiền 3, xu 1 và 2. Đếm cách chọn ra mấy, đếm thứ tự ra mấy? Vòng lặp nào quyết định?
7. Tìm lỗi: `table = [[0] * n] * m`.
8. Nén bài 115 còn một hàng thì phải duyệt `j` từ phải sang trái. Duyệt ngược lại thì sai thế nào?
9. Bài 329 vì sao dùng đệ quy có nhớ mà không lặp theo hàng và cột? Vì sao không cần đánh dấu ô đã đi?

<details><summary>Đáp án gợi ý</summary>

1. Ô nghĩa là gì; suy ra từ ô nào; biên; thứ tự duyệt.
2. Độ dài dãy con chung dài nhất của `i` chữ đầu của `a` và `j` chữ đầu của `b`. Có thêm hàng rỗng nên lệch một.
3. Đáp án 1. Hàng cuối của bảng là 0, 1, 1.
4. Trên: xóa. Trái: thêm. Chéo: thay, hoặc giữ nguyên nếu hai chữ giống nhau.
5. `i`: phải xóa hết `i` chữ.
6. 2 cách chọn (1+1+1, 1+2); 3 thứ tự. Vòng ngoài là xu thì đếm cách chọn, là tổng thì đếm thứ tự.
7. Mọi hàng là cùng một danh sách.
8. `ways[j - 1]` đã được cập nhật bằng chữ hiện tại, nên một chữ bị dùng hai lần.
9. Ô cần dùng có thể nằm ở cả bốn hướng. Đường phải tăng nghiêm ngặt nên không thể quay lại.

</details>
