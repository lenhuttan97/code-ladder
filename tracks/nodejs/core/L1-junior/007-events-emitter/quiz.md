# Quiz: EventEmitter

1. Dùng sự kiện thay cho gọi trực tiếp có lợi gì? Bất lợi gì khi đọc code?
2. `on` và `once` khác nhau thế nào?
3. `emit` có chờ listener chạy xong không?
4. Sự kiện `error` khác các sự kiện khác ở đâu?
5. **Đoán output.**
   ```js
   import { EventEmitter } from "node:events";
   const e = new EventEmitter();
   e.on("x", () => console.log(1));
   e.once("x", () => console.log(2));
   e.emit("x");
   e.emit("x");
   ```
6. Phát sự kiện trước khi có ai đăng ký thì sao?
7. **Tìm lỗi.** `e.on("x", () => f()); e.off("x", () => f());` không gỡ được. Sửa.
8. **Tìm lỗi.** Cảnh báo `MaxListenersExceededWarning: 11 data listeners added`. Nguyên nhân thường gặp?
9. Listener thứ nhất ném lỗi. Listener thứ hai có chạy không?
10. Kể ba thứ có sẵn trong Node.js phát sự kiện.

<details>
<summary>Đáp án gợi ý</summary>

1. Thêm việc mới không sửa bên phát. Bất lợi: nhìn chỗ `emit` không biết chuyện gì sẽ xảy ra.
2. Mọi lần; đúng một lần rồi tự gỡ.
3. Có, vì chạy đồng bộ. (Listener `async` thì chỉ chờ tới `await` đầu tiên.)
4. Không ai nghe thì lỗi được ném ra và chương trình dừng.
5. `1 2 1`.
6. Không có gì xảy ra, sự kiện không được giữ lại.
7. Hai hàm mũi tên khác nhau. Đặt tên: `const g = () => f(); e.on("x", g); e.off("x", g);`.
8. Đăng ký listener trong hàm được gọi nhiều lần mà không gỡ.
9. Không; lỗi văng ra chỗ `emit`.
10. Máy chủ HTTP, stream, `process`.

</details>
