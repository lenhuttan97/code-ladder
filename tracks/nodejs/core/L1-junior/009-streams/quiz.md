# Quiz: Stream

1. `readFile` và `createReadStream` dùng bộ nhớ khác nhau thế nào với file 2 GB?
2. Ba loại stream là gì? Nén file dùng loại nào ở giữa?
3. `pipeline` lo giúp ba việc gì?
4. Backpressure là gì? Không có nó thì sao?
5. Vì sao đọc theo dòng cần `readline`, không tự `split("\n")` từng mảnh?
6. **Đoán.** File 200 KB đọc bằng `createReadStream` mặc định cho khoảng mấy mảnh?
7. **Tìm lỗi.** Máy chủ sập khi khách tải một file không tồn tại qua `createReadStream(...).pipe(res)`. Vì sao?
8. **Tìm lỗi.** Dùng stream nhưng bộ nhớ vẫn tăng bằng kích thước file. Bạn tìm gì trong code?
9. Khi nào **không** cần stream?
10. Kể hai stream có sẵn trong mọi chương trình Node.js.

<details>
<summary>Đáp án gợi ý</summary>

1. Hơn 2 GB so với vài chục KB mỗi lúc.
2. Readable, Writable, Transform. Transform.
3. Chuyển lỗi và dọn dẹp, chờ kết thúc, backpressure.
4. Tạm dừng đọc khi ghi không kịp. Không có thì dữ liệu dồn trong RAM.
5. Mảnh có thể cắt giữa dòng.
6. Bốn: 64 + 64 + 64 + 8 KB.
7. Sự kiện `error` không ai nghe. Dùng `pipeline` và bắt lỗi.
8. Mảng gom mọi mảnh, hoặc nối chuỗi dần.
9. File nhỏ và cần toàn bộ nội dung một lúc, ví dụ file cấu hình JSON.
10. `process.stdin`, `process.stdout` (và `process.stderr`).

</details>
