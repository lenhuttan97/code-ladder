# Quiz: Tiến trình con

Trả lời mà không mở lại bài.

1. Chọn hàm: (a) lấy tên nhánh git hiện tại; (b) chuyển một video 2 GB và hiện tiến độ; (c) chạy `report.mjs` và nhận object kết quả.
2. Người dùng nhập `a.png; rm -rf ~`. Dòng nào nguy hiểm, và vì sao? `exec('convert ' + name)` hay `execFile('convert', [name])`.
3. `spawn` một lệnh không tồn tại. Lỗi đến bằng cách nào?
4. Lệnh thất bại với mã 2 nhưng chương trình báo "xong". Thiếu kiểm tra gì?
5. Chương trình con treo vì bạn gửi dữ liệu qua `stdin` mà nó cứ chờ thêm. Quên gì?
6. Vì sao nên chờ sự kiện `close` thay vì `exit`?
7. Tên file là `--help`. Chuyện gì xảy ra, và chặn thế nào?
8. Vì sao không nên `fork` một tiến trình cho mỗi request HTTP?

<details><summary>Đáp án gợi ý</summary>

1. (a) `execFile`; (b) `spawn`; (c) `fork`.
2. `exec`: shell hiểu `;` là lệnh mới. `execFile` coi cả chuỗi là một tham số.
3. Sự kiện `error` với `code` là `ENOENT`.
4. Mã thoát trong sự kiện `close`.
5. `child.stdin.end()`.
6. Khi `close`, các ống đã đọc hết.
7. Chương trình coi nó là tùy chọn. Đặt `--` trước nó.
8. Khởi động chậm và tốn bộ nhớ; nhiều request sẽ làm cạn máy.

</details>
