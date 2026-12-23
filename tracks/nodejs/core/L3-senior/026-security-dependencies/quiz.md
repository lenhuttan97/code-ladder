# Quiz: Bảo mật phụ thuộc

Trả lời mà không mở lại bài.

1. Cài một package mà chưa `import` nó. Nó đã chạy được gì chưa?
2. `package.json` ghi `^2.1.0`. Bản nào được chấp nhận: 2.0.9, 2.1.5, 2.9.0, 3.0.0?
3. `npm install` và `npm ci` khác nhau thế nào khi `package.json` lệch với lockfile?
4. `npm audit` báo lỗ hổng nghiêm trọng trong một package chỉ dùng để chạy test. Xử lý thế nào?
5. Vì sao `merge({}, JSON.parse(body))` tự viết có thể làm mọi object có thêm thuộc tính?
6. Kể hai khóa cần chặn ngoài `__proto__`. Cách nào tốt hơn việc chặn khóa?
7. Đồng nghiệp gặp xung đột ở `package-lock.json` và xóa file đi. Rủi ro gì?
8. `npm audit` không báo gì. Còn những rủi ro nào?

<details><summary>Đáp án gợi ý</summary>

1. Với npm 11 trở về trước thì có: script `preinstall`, `postinstall`. Từ npm 12, chúng bị chặn cho tới khi bạn cho phép.
2. 2.1.5 và 2.9.0.
3. `install` sửa lockfile; `ci` báo lỗi và dừng.
4. Ưu tiên thấp hơn, vẫn nâng cấp khi thuận tiện. Kiểm tra xem CI có xử lý dữ liệu lạ bằng nó không.
5. Khóa `__proto__` dẫn hàm gộp tới `Object.prototype`.
6. `constructor`, `prototype`. Tốt hơn: chỉ chép những trường đã biết.
7. Mọi package được nâng lên bản mới nhất trong khoảng cho phép mà không ai xem.
8. Package bị chiếm chưa ai phát hiện, tên giả, script lúc cài, lỗi trong code của mình.

</details>
