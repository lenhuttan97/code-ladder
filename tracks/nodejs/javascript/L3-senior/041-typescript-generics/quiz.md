# Quiz: Generic

Trả lời mà không mở lại bài.

1. `function first(items: any[]): any` mất đi điều gì so với bản generic?
2. Viết chữ ký generic cho hàm trả phần tử đầu, có tính tới mảng rỗng.
3. Vì sao phải viết `T extends { length: number }` mới dùng được `a.length`?
4. `pluck(users, 'agee')`: ai phát hiện, ở bước nào, nhờ phần nào của chữ ký?
5. `T[K]` nghĩa là gì? Cho `T = { id: number; name: string }` và `K = 'name'`.
6. Đoạn nào nên bỏ generic: `function log<T>(x: T): void`, `function pair<T>(a: T, b: T): T[]`?
7. `parseAs<User>(text)` qua được `tsc` mà vẫn hỏng khi chạy. Vì sao?
8. `Partial<Settings>` làm gì? Khi nào hữu ích?

<details><summary>Đáp án gợi ý</summary>

1. Kiểu của phần tử. Mọi phép dùng sau đó không còn được kiểm tra.
2. `function first<T>(items: readonly T[]): T | undefined`.
3. Không ràng buộc thì `T` có thể là số, không có `length`.
4. `tsc`, trước khi chạy, nhờ `K extends keyof T`.
5. Kiểu của thuộc tính `K` trong `T`: `string`.
6. Bỏ ở `log`, vì `T` chỉ xuất hiện một lần. `pair` thì giữ, vì `T` nối hai tham số với kết quả.
7. Không có gì kiểm tra dữ liệu; generic ở đây chỉ là ép kiểu.
8. Mọi thuộc tính thành tùy chọn; hợp với hàm cập nhật một phần.

</details>
