# Quiz: Chuẩn ECMAScript

Trả lời mà không mở lại bài.

1. Giai đoạn 2.7, 3 và 4 khác nhau thế nào?
2. Tính năng đã ở giai đoạn 4 mà chạy trên máy chủ lại báo lỗi. Có mâu thuẫn không?
3. Tính năng nào polyfill được: `Array.prototype.at`, `using`, `Promise.try`, toán tử `?.`? Vì sao?
4. Vì sao đoạn `if (supported) { cú pháp mới }` vẫn làm hỏng cả file?
5. Kể một hậu quả thật của việc các thư viện thêm hàm vào `Array.prototype`.
6. Ứng dụng nội bộ chạy Node.js 26 và thư viện npm công khai: quyết định dùng `Temporal` khác nhau ra sao?
7. `map.get(key) ?? map.set(key, value)` để "lấy hoặc thêm" sai trong trường hợp nào?
8. Viết một luật ngắn cho đội về việc dùng tính năng mới.

<details><summary>Đáp án gợi ý</summary>

1. 2.7: thiết kế xong, đang hoàn thiện bộ kiểm tra. 3: engine cài đặt và thu kinh nghiệm. 4: ít nhất hai bản cài đặt đạt bộ kiểm tra, vào ấn bản kế tiếp.
2. Không. Chuẩn đã có, nhưng phiên bản engine trên máy chủ có thể chưa hỗ trợ.
3. `at` và `Promise.try` là API nên polyfill được. `using` và `?.` là cú pháp nên phải dịch.
4. Engine phân tích cú pháp toàn bộ file trước khi chạy, gặp cú pháp lạ là dừng.
5. TC39 phải tránh tên đã bị chiếm, như `flat` thay cho `flatten`, để không làm hỏng website cũ.
6. Ứng dụng kiểm soát môi trường nên dùng được. Thư viện phải chạy trên mọi phiên bản đã hứa hỗ trợ.
7. Khi giá trị đang lưu là `null` hoặc `undefined`. Ngoài ra `map.set` trả về map, không trả về giá trị.
8. Ví dụ: "Chỉ dùng tính năng giai đoạn 4, có trong mọi phiên bản ghi ở `engines`; ngoại lệ phải nằm sau một module bọc."

</details>
