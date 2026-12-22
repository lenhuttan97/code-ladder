# Quiz: Module ES

Trả lời mà không mở lại bài.

1. Viết cú pháp nhập: (a) named export `sum`; (b) default export của `./User.mjs`; (c) cả hai từ cùng một file.
2. Nêu hai cách để Node.js coi một file là module ES.
3. File `config.mjs` có `console.log('load')` và được năm file nhập. Dòng đó in mấy lần?
4. Tìm hai lỗi: `import { readTime } from 'utils/time';` với file `utils/time.mjs` của chính dự án.
5. `import { total } from './cart.mjs'; total = 0;` có chạy không? Muốn đặt lại `total` thì làm thế nào?
6. Vì sao named export an toàn hơn default export khi đổi tên hàm?
7. Chỉ khi người dùng bấm "Xuất PDF" mới cần `pdf.mjs`, một file rất nặng. Viết thế nào?
8. A nhập B, B nhập A. Triệu chứng thường gặp là gì? Sửa thế nào?

<details><summary>Đáp án gợi ý</summary>

1. (a) `import { sum } from './math.mjs'`; (b) `import User from './User.mjs'`; (c) `import User, { sum } from './file.mjs'`.
2. Đuôi `.mjs`, hoặc `"type": "module"` trong `package.json`.
3. Một lần.
4. Thiếu `./` ở đầu và thiếu đuôi `.mjs`.
5. Không: giá trị nhập vào chỉ đọc. Module `cart` phải xuất một hàm `reset`.
6. Tên nhập phải khớp, nên quên sửa một chỗ là lỗi ngay. Default thì mỗi nơi đặt một tên.
7. `const { exportPdf } = await import('./pdf.mjs');` bên trong hàm xử lý.
8. `Cannot access ... before initialization`. Tách phần dùng chung ra file thứ ba.

</details>
