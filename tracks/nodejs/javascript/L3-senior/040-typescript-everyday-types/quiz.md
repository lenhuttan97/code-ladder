# Quiz: Kiểu thường dùng

Trả lời mà không mở lại bài.

1. Với `value: string | number`, việc nào được phép ngay: `value.toUpperCase()`, `String(value)`? Vì sao?
2. Narrowing là gì? Kể ba phép kiểm tra tạo ra nó.
3. Viết union có nhãn cho thông báo: email có `address`, SMS có `phone`.
4. Vì sao union có nhãn tốt hơn một `interface` có nhiều thuộc tính `?`
5. `assertNever(payment)` ở nhánh `default` giúp gì khi thêm dạng mới?
6. Tìm lỗi: `if (!quantity) return 'unknown'` khi `quantity: number | undefined`.
7. Vì sao gán kết quả `JSON.parse` vào biến `unknown`?
8. `value is User` hứa với TypeScript điều gì? Nếu thân hàm kiểm tra sai thì sao?
9. Khi nào bắt buộc dùng `type` thay cho `interface`?

<details><summary>Đáp án gợi ý</summary>

1. `String(value)` được, vì đúng với cả hai. `toUpperCase` chỉ có ở chuỗi.
2. Sau khi kiểm tra, TypeScript loại bớt khả năng. `typeof`, `=== null`, kiểm tra nhãn, `Array.isArray`, `in`.
3. `type Notice = { kind: 'email'; address: string } | { kind: 'sms'; phone: string }`.
4. Thuộc tính đi đúng với nhãn; không tạo được tổ hợp vô lý, và kiểm tra nhãn xong là dùng được ngay.
5. Dạng chưa xử lý không gán được vào `never`, nên `tsc` báo lỗi tại đó.
6. Số 0 cũng bị coi là không biết. So với `undefined`.
7. `any` cho qua mọi thứ; `unknown` buộc phải kiểm tra.
8. Trả `true` nghĩa là giá trị đúng kiểu `User`. Kiểm tra sai thì TypeScript vẫn tin, và lỗi lộ khi chạy.
9. Khi đặt tên cho union hoặc kiểu không phải object.

</details>
