# Quiz: Thư viện tiện ích có kiểu

Trả lời mà không mở lại bài.

1. `items[0] || fallback` sai với đầu vào nào? Viết lại điều kiện đúng.
2. `readonly T[]` ở tham số giúp phát hiện lỗi gì trong `sortBy` cũ?
3. Vì sao `[...].sort((a, b) => a.name - b.name)` không sắp được chuỗi?
4. `noUncheckedIndexedAccess` đổi kiểu của `items[0]` thành gì? Lợi ích?
5. Lỗi nào sau đây `tsc` không thể bắt: gọi thiếu tham số, sắp sai chiều, trả về thiếu thuộc tính, `size = 0`?
6. `Pick<User, 'id' | 'name'>` khác `Omit<User, 'password'>` ở đâu khi sau này `User` có thêm thuộc tính `token`?
7. Khi nào một phép `as` chấp nhận được?
8. Đồng nghiệp chuyển file sang `.ts` và thêm 40 chữ `any`. Nhận xét thế nào khi review?

<details><summary>Đáp án gợi ý</summary>

1. Phần tử đầu là `0`, `''` hoặc `false`. Hỏi `items.length === 0`.
2. `items.sort()` sửa mảng của người gọi; mảng `readonly` không có `sort`.
3. Trừ hai chuỗi ra `NaN`. Dùng `localeCompare`.
4. `T | undefined`; buộc xử lý mảng rỗng.
5. Sắp sai chiều và `size = 0`: đúng kiểu nhưng sai giá trị.
6. `Pick` vẫn chỉ có hai thuộc tính. `Omit` sẽ tự có thêm `token`, dễ lộ ra ngoài.
7. Khi phạm vi nhỏ, bạn biết điều `tsc` không suy ra được, và có test.
8. `any` tắt kiểm tra, nên việc chuyển gần như chưa có ích. Thay bằng generic hoặc `unknown`, làm từng hàm.

</details>
