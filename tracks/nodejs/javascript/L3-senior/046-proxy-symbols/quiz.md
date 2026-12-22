# Quiz: Proxy, Reflect và Symbol

Trả lời mà không mở lại bài.

1. Thao tác `delete p.x` và `'x' in p` đi vào bẫy nào?
2. Thao tác không có bẫy tương ứng thì sao?
3. Vì sao bẫy `set` phải trả `true`? Quên thì thấy lỗi gì, và giá trị có được ghi không?
4. Viết bẫy `get` trả `0` cho thuộc tính không tồn tại, để dùng làm bộ đếm.
5. `Symbol('id') === Symbol('id')` cho gì? Vì sao điều đó hữu ích?
6. Khóa symbol có giữ bí mật được không?
7. Thêm gì vào object để viết được `[...myObject]`?
8. Bọc một `Map` bằng `new Proxy(map, {})` rồi gọi `.get('a')`. Dự đoán kết quả.
9. Cho một lý do không nên dùng proxy trong code nghiệp vụ.

<details><summary>Đáp án gợi ý</summary>

1. `deleteProperty`; `has`.
2. Đi thẳng tới `target`.
3. JavaScript coi giá trị khác `true` là thất bại: `TypeError ... trap returned falsish`. Giá trị vẫn có thể đã được ghi.
4. `get: (t, k, r) => (Reflect.has(t, k) ? Reflect.get(t, k, r) : 0)`.
5. `false`. Khóa của bạn không trùng khóa của thư viện khác.
6. Không; `Object.getOwnPropertySymbols` vẫn thấy.
7. Phương thức `[Symbol.iterator]`, thường viết bằng generator.
8. `TypeError`: `this` là proxy, không phải `Map` thật.
9. Che giấu hành vi: một phép gán bình thường có thể ném lỗi hoặc gây việc khác; cũng chậm hơn.

</details>
