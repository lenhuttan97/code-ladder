# Quiz: Tham chiếu và bộ nhớ

Trả lời mà không mở lại bài.

1. Hàm `f(list)` chạy `list.push(1)` rồi `list = []`. Người gọi thấy gì?
2. `{ a: 1 } === { a: 1 }` cho gì, vì sao?
3. Object có `Date`, `Set` và một hàm. `structuredClone` và JSON xử lý từng thứ thế nào?
4. Object được dọn khi nào? Đặt biến thành `null` có luôn giải phóng bộ nhớ không?
5. `const cache = new Map()` ở đầu file, mỗi yêu cầu thêm một mục. Vấn đề là gì? Nêu hai cách sửa.
6. `WeakMap` khác `Map` ở điểm nào? Vì sao không hỏi được nó có bao nhiêu mục?
7. Tạo bảng 3 × 3 bằng `new Array(3).fill(new Array(3).fill(0))`. Gán một ô thì sao?
8. `const user = Object.freeze({ tags: [] })`. `user.tags.push('x')` có chạy không?
9. Bấm nút một lần mà hàm chạy bốn lần. Nguyên nhân thường gặp?

<details><summary>Đáp án gợi ý</summary>

1. Mảng có thêm số 1. Việc gán lại không ảnh hưởng tới biến của người gọi.
2. `false`: hai địa chỉ khác nhau.
3. `structuredClone`: chép đúng `Date`, `Set`; gặp hàm thì `DataCloneError`. JSON: `Date` thành chuỗi, `Set` thành `{}`, hàm biến mất.
4. Khi không còn đường nào tới nó. Không, nếu còn biến hay `Map` khác giữ.
5. Lớn mãi. Giới hạn số mục, xóa khi hết hạn, hoặc `WeakMap` nếu khóa là object.
6. Không giữ khóa sống. Mục có thể biến mất bất cứ lúc nào GC chạy, nên số lượng không có ý nghĩa ổn định.
7. Cả ba hàng cùng đổi, vì là một mảng.
8. Có. `freeze` chỉ khóa lớp ngoài.
9. Listener được đăng ký lại nhiều lần mà không gỡ.

</details>
