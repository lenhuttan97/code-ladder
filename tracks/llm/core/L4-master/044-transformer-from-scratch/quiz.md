# Quiz: attention và khối transformer

Trả lời mà không mở lại bài.

1. Query, key, value của một token dùng để làm gì?
2. Viết công thức attention.
3. Vì sao chia cho `√d_k`? Chuyện gì xảy ra khi bỏ nó với vector dài?
4. Ba token có điểm của token thứ hai là `[3, 3, 9]` (giả sử `d_k = 1`), mask nhân quả bật. Trọng số của nó là gì?
5. Tìm lỗi: `w = scores.softmax(-1).masked_fill(future, 0)`.
6. `x` có shape `(2, 10, 64)`, dùng 8 head. Shape của `q` trong hàm attention?
7. Trong một khối, bước nào cho các token trao đổi thông tin, bước nào không?
8. Bạn đổi token cuối của câu. Đầu ra của token nào đổi?

<details><summary>Đáp án gợi ý</summary>

1. Query: đang tìm gì. Key: để token khác chấm điểm. Value: nội dung được lấy đi.
2. `softmax(Q Kᵀ / √d_k) V`.
3. Phương sai của tích vô hướng tăng theo `d_k`; không chia thì `softmax` dồn gần hết vào một token và gradient rất nhỏ.
4. `[0.5, 0.5, 0]`. Sai thường gặp: cho token thứ ba trọng số cao nhất vì điểm 9, quên rằng nó ở tương lai.
5. Che sau `softmax` làm hàng không cộng bằng 1. Phải `masked_fill(future, -inf)` rồi mới `softmax`.
6. `(2, 8, 10, 8)`.
7. Attention trao đổi giữa các token; feed-forward xử lý từng token riêng.
8. Chỉ token cuối, vì không token nào đứng sau để nhìn thấy nó.

</details>
