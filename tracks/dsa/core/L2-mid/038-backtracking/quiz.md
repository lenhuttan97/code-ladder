# Quiz: Quay lui

Trả lời mà không mở lại bài.

1. Kể ba bước của khung quay lui. Bước nào hay bị quên, và hậu quả là gì?
2. Vì sao phải chép `path` khi đưa vào kết quả?
3. Vẽ cây lựa chọn của mọi hoán vị `[1, 2, 3]`. Có mấy lá?
4. Khi nào gọi đệ quy với `i`, khi nào với `i + 1`?
5. Với `[1, 1, 2]`, vì sao điều kiện bỏ trùng là `i > start` chứ không phải `i > 0`?
6. Đoán kết quả của `combination_sum([2, 3], 6)`.
7. Vì sao `break` trong Combination Sum chỉ đúng khi mảng đã sắp?
8. Đề cho `n <= 100000` và hỏi "đếm số tập con có tổng bằng k". Có nên quay lui không?
9. Trong Word Search, quên trả lại chữ cho ô sau khi thử thì lỗi gì xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Chọn, đi tiếp, bỏ chọn. Hay quên bỏ chọn: lựa chọn cũ dính sang nhánh khác.
2. `path` là một danh sách dùng chung và còn bị sửa tiếp.
3. 6 lá.
4. `i` khi được dùng lại phần tử, `i + 1` khi không.
5. `i > start` chỉ cấm trùng trong cùng một tầng. `i > 0` cấm luôn việc chọn cả hai số 1.
6. `[[2, 2, 2], [3, 3]]`.
7. `break` bỏ mọi số phía sau; chỉ an toàn khi chúng đều lớn hơn hoặc bằng số hiện tại.
8. Không: `2ⁿ` quá lớn. Đề đếm kiểu này thường cần quy hoạch động.
9. Các đường đi sau thấy ô trống và không đi qua được, nên bỏ sót đáp án; bảng của nơi gọi cũng bị hỏng.

</details>
