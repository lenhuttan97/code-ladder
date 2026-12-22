# Quiz: npm và package.json

1. `package.json` và `package-lock.json` khác nhau thế nào? Commit file nào?
2. Xếp vào `dependencies` hay `devDependencies`: thư viện web, công cụ kiểm thử, công cụ định dạng code, trình điều khiển cơ sở dữ liệu.
3. `^2.3.0` cho phép bản nào: 2.2.9, 2.9.0, 3.0.0? Còn `~2.3.0`?
4. `npm install` và `npm ci` khác nhau ở điểm nào?
5. Viết script `dev` chạy `app.js` và tự chạy lại khi file đổi.
6. `npx` làm gì? Rủi ro nào khi chạy một tên lạ?
7. Ý nghĩa ba số của `4.2.1`? Nâng lên `5.0.0` cần lưu ý gì?
8. **Tìm lỗi.** Tải dự án về, `npm start` báo `Cannot find package 'express'`. Thiếu bước nào?
9. **Tìm lỗi.** Máy bạn chạy tốt, máy đồng nghiệp hỏng, cả hai cài hôm nay và hôm qua. Dự án không có lockfile. Giải thích.
10. Vì sao không commit `node_modules`?

<details>
<summary>Đáp án gợi ý</summary>

1. Mong muốn (khoảng phiên bản) và chính xác (đã cài). Commit cả hai.
2. chạy, dev, dev, chạy.
3. `^`: chỉ 2.9.0. `~`: không bản nào trong ba (chỉ 2.3.x).
4. `install` có thể cập nhật lockfile; `ci` cài đúng lockfile, lệch thì báo lỗi, và xóa `node_modules` trước.
5. `"dev": "node --watch app.js"`.
6. Chạy công cụ của dự án hoặc tải tạm về chạy. Tên lạ có thể là gói độc hại.
7. Major, minor, patch. Major mới có thể phá cách dùng cũ: đọc ghi chú phát hành.
8. `npm install` (hoặc `npm ci`).
9. `^` cho hai người hai bản khác nhau của một thư viện.
10. Lớn, tạo lại được từ lockfile, và có phần phụ thuộc hệ điều hành.

</details>
