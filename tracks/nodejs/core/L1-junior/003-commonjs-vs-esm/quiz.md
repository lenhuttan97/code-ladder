# Quiz: CommonJS và ESM

1. Viết cùng một dòng nhập hàm `add` từ `math.js` bằng hai kiểu.
2. Node.js dựa vào những gì để biết file `.js` là ESM hay CJS?
3. Vì sao Node.js có hai hệ thống module?
4. `"node:path"`, `"./path.js"`, `"path-to-regexp"`: mỗi cái lấy từ đâu?
5. Xuất có tên hơn xuất mặc định ở điểm nào?
6. Module được nhập từ ba file khác nhau. Code của nó chạy mấy lần?
7. **Tìm lỗi.** `__dirname is not defined in ES module scope`. Sửa.
8. **Tìm lỗi.** `Cannot find package 'utils.js'` khi viết `import x from "utils.js"`. Vì sao gọi là package?
9. Dự án ESM cần giữ một file cấu hình dùng `module.exports`. Làm thế nào?
10. Bài hướng dẫn cũ dùng `const express = require("express")`. Viết lại cho dự án ESM.

<details>
<summary>Đáp án gợi ý</summary>

1. `const { add } = require("./math");` và `import { add } from "./math.js";`
2. `"type"` trong `package.json` gần nhất (hoặc đuôi `.mjs`/`.cjs`).
3. CommonJS có trước; chuẩn JavaScript thêm ESM sau.
4. Có sẵn trong Node.js; file của bạn; `node_modules`.
5. Sai tên là lỗi ngay, dễ tìm và đổi tên trong cả dự án.
6. Một lần; các lần sau dùng lại.
7. `import.meta.dirname`.
8. Không có `./` nên Node.js tìm trong `node_modules`. Viết `"./utils.js"`.
9. Đặt đuôi `.cjs`.
10. `import express from "express";`

</details>
