# Quiz: Bên trong engine

Trả lời mà không mở lại bài.

1. JIT là gì? Vì sao engine không biên dịch tối ưu mọi hàm ngay từ đầu?
2. Deoptimization xảy ra khi nào? Cho một ví dụ.
3. `{ a: 1, b: 2 }` và `{ b: 2, a: 1 }` có chung hidden class không? Vì sao?
4. Inline cache nhớ điều gì, và điều gì làm nó kém hiệu quả?
5. Đếm số lần xuất hiện của từ do người dùng nhập. Vì sao object thường cho kết quả sai với từ `constructor`?
6. Mảng `[1, 2, 3]` nhận thêm `'x'` rồi bỏ `'x'` ra. Loại của mảng có trở lại như cũ không?
7. Đồng nghiệp muốn sắp lại thứ tự thuộc tính trong 300 file. Bạn hỏi gì?
8. Vì sao benchmark `for` rỗng một triệu vòng không cho biết gì nhiều?

<details><summary>Đáp án gợi ý</summary>

1. Biên dịch trong lúc chạy. Tối ưu tốn thời gian và cần dữ liệu về cách hàm được dùng, nên chỉ đáng làm với hàm chạy nhiều.
2. Khi phỏng đoán sai, ví dụ hàm luôn nhận số bỗng nhận chuỗi.
3. Không. Hidden class phụ thuộc thứ tự thêm thuộc tính.
4. Nhớ hình dạng đã gặp và vị trí của thuộc tính. Gặp nhiều hình dạng ở cùng một chỗ thì kém hiệu quả.
5. `constructor` đã có sẵn từ prototype, nên phép đếm bắt đầu từ một hàm thay vì 0. Dùng `Map`.
6. Không. Loại của mảng chỉ đi theo một chiều.
7. Profile có chỉ ra chỗ nào nóng không? Không có số đo thì thay đổi đó chỉ tạo rủi ro.
8. Engine có thể bỏ hẳn vòng lặp vì không ai dùng kết quả.

</details>
