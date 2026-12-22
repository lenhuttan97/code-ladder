# Quiz: Bộ nạp module

Trả lời mà không mở lại bài.

1. Kể ba bước từ `require('./x')` tới lúc có kết quả.
2. `require`, `module`, `__dirname` từ đâu mà có trong file CommonJS?
3. Vì sao cache phải được ghi trước khi chạy module?
4. `a.cjs` và `b.cjs` cần nhau. `b` thấy gì khi `require('./a.cjs')` lúc `a` đang chạy dở?
5. File có trên đĩa nhưng `import 'pkg/internal.js'` báo `ERR_PACKAGE_PATH_NOT_EXPORTED`. Vì sao?
6. `exports = { run }` không có tác dụng. Giải thích và sửa.
7. `const { total } = require('./x')` rồi `x` tăng `total`. Biến của bạn có đổi không? Với `import { total }` thì sao?
8. `error instanceof ShopError` cho `false` dù rõ ràng là `ShopError`. Nêu một nguyên nhân liên quan tới module.

<details><summary>Đáp án gợi ý</summary>

1. Phân giải thành đường dẫn; nạp (đọc và bọc); chạy một lần rồi cất vào cache.
2. Là tham số của hàm bọc quanh mã nguồn.
3. Để vòng phụ thuộc không lặp vô hạn: lần `require` thứ hai lấy được object đang dở.
4. Object `exports` chưa đầy đủ, chỉ gồm phần đã gán tới lúc đó.
5. Package có trường `exports` và không liệt kê đường dẫn đó.
6. `exports` là biến cục bộ trỏ tới `module.exports`; gán lại chỉ đổi biến. Dùng `module.exports = { run }`.
7. Không, vì đã chép giá trị. Với ESM thì có, vì là liên kết sống.
8. Có hai bản của thư viện: hai phiên bản trong `node_modules`, hoặc một bản ESM và một bản CJS.

</details>
