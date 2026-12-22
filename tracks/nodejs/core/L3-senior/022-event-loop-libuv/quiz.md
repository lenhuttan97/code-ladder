# Quiz: Event loop và libuv

Trả lời mà không mở lại bài.

1. Trong callback của `readFile`, gọi `setTimeout(a, 0)`, `setImmediate(b)`, `process.nextTick(c)`, `Promise.resolve().then(d)`. Thứ tự chạy?
2. Vì sao Node.js giữ được hàng nghìn kết nối với một luồng JavaScript?
3. Việc nào dùng thread pool: đọc file, nhận dữ liệu HTTP, `crypto.scrypt`, vòng lặp `for`?
4. 12 lần `pbkdf2` cùng lúc, mỗi lần 100 ms, pool mặc định, máy 8 nhân. Khoảng bao lâu xong?
5. Vì sao `await Promise.resolve()` trong vòng lặp dài không giúp server trả lời request khác?
6. Chỉ số nào cho biết event loop đang bị chặn?
7. Đồng nghiệp bọc vòng lặp tính toán 3 giây trong `async function` và nói giờ đã bất đồng bộ. Trả lời thế nào?
8. Khi nào dùng `...Sync` là chấp nhận được?

<details><summary>Đáp án gợi ý</summary>

1. `c`, `d`, `b`, `a`.
2. Hệ điều hành báo khi có dữ liệu; luồng JavaScript chỉ chạy khi có việc.
3. Đọc file và `scrypt`. HTTP do hệ điều hành báo; vòng lặp chạy trên luồng chính.
4. Khoảng 300 ms: 4 việc mỗi đợt, 3 đợt.
5. Nó chỉ tạo microtask, và microtask chạy hết trước khi vòng lặp sang pha khác.
6. `monitorEventLoopDelay`, nhìn giá trị lớn nhất và phân vị cao.
7. `async` không đổi luồng. Vẫn chặn 3 giây. Cắt lát hoặc dùng worker thread.
8. Lúc khởi động, trước khi nhận request, và trong script dòng lệnh.

</details>
