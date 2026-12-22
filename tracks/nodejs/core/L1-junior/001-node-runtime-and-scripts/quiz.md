# Quiz: Node.js và script

1. Phân biệt JavaScript và Node.js trong hai câu.
2. Thứ nào có trong trình duyệt mà không có trong Node.js, và ngược lại? Mỗi bên hai ví dụ.
3. LTS là gì? Vì sao nên dùng cho dự án thật?
4. `node a.js x y`: `process.argv` có mấy phần tử? `x` ở vị trí nào?
5. Mã thoát 0 và 1 có nghĩa gì? Ai dùng tới nó?
6. **Đoán output** khi chạy `node a.js 5 10`:
   ```js
   const [a, b] = process.argv.slice(2);
   console.log(a > b);
   ```
7. `console.log` và `console.error` khác nhau thế nào khi gõ `node a.js > out.txt`?
8. **Tìm lỗi.** Script kiểm tra dữ liệu in "Lỗi!" nhưng CI vẫn báo xanh. Thiếu gì?
9. `node --watch` giúp gì? Có nên dùng trên máy chủ thật không?
10. Vì sao ưu tiên `process.exitCode = 1` hơn `process.exit(1)`?

<details>
<summary>Đáp án gợi ý</summary>

1. JavaScript là ngôn ngữ. Node.js là môi trường chạy nó ngoài trình duyệt, thêm khả năng làm việc với hệ điều hành.
2. Trình duyệt: `document`, `window`. Node.js: `fs`, `process`.
3. Bản được hỗ trợ dài hạn, nhận bản vá trong nhiều năm.
4. 4; vị trí 2.
5. Thành công; thất bại. Shell, CI, chương trình gọi nó.
6. `true`: so chuỗi, `"5" > "10"`. Đáp án sai thường gặp: `false`.
7. `log` vào file, `error` vẫn hiện trên màn hình.
8. `process.exitCode = 1`.
9. Tự chạy lại khi file đổi, tiện khi lập trình. Không dùng cho máy chủ thật.
10. Cho phép chương trình in và dọn dẹp xong rồi mới kết thúc.

</details>
