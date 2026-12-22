# Quiz: Biến môi trường

1. Vì sao không ghi thẳng địa chỉ cơ sở dữ liệu vào code?
2. `process.env.PORT` có kiểu gì? Biến không có thì sao?
3. Viết lệnh chạy `app.js` với `PORT=5000` mà không sửa file nào.
4. `.env` và `.env.example` khác nhau ở nội dung và ở Git thế nào?
5. Biến có cả ở shell lẫn trong file `--env-file`. Bên nào thắng?
6. **Đoán output.** `PORT=3000 node -e "console.log(process.env.PORT + 1)"`
7. Vì sao kiểm tra cấu hình lúc khởi động, không đợi tới lúc dùng?
8. **Tìm lỗi.** `if (process.env.ENABLE_CACHE)` luôn chạy dù đặt `ENABLE_CACHE=0`.
9. **Tìm lỗi.** `loadConfig` đặt `apiKey: env.API_KEY ?? "test-key"`. Rủi ro gì trên máy chủ thật?
10. Khóa API thanh toán để ở đâu khi phát triển, khi chạy thật?

<details>
<summary>Đáp án gợi ý</summary>

1. Mỗi nơi chạy một khác, và bí mật sẽ nằm trong Git.
2. Chuỗi; `undefined`.
3. `PORT=5000 node app.js`.
4. `.env` có giá trị thật, không commit; `.env.example` chỉ có tên, có commit.
5. Shell.
6. `30001`.
7. Hỏng ngay lúc triển khai, có người đang xem, thay vì lúc khách đang dùng.
8. `"0"` là chuỗi khác rỗng nên "đúng". So với giá trị cụ thể.
9. Quên đặt biến thì chương trình vẫn chạy với khóa sai mà không ai biết.
10. `.env` không commit; biến môi trường hoặc kho bí mật của nền tảng triển khai.

</details>
