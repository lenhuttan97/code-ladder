title: "Mini-project: trang giới thiệu"
+ https://expressjs.com/en/starter/basic-routing.html  # route cơ bản
+ https://expressjs.com/en/guide/using-middleware.html  # thứ tự middleware
+ https://expressjs.com/en/starter/static-files.html  # express.static

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng server ba route, một middleware log và một thư mục tĩnh.
2. Tách việc tạo `app` khỏi việc mở cổng.
3. Ghi log mã trạng thái sau khi đã trả lời.
4. Viết test bằng `node:test`.

# Giải thích

Bốn bài trước đủ để làm một trang nhỏ. Hai ý mới:

- `createApp()` **trả về** `app`, không gọi `listen`. File chạy thật và file test đều dùng nó.
- Mã trạng thái chỉ biết sau khi route chạy. Sự kiện `finish` của `res` báo lúc phản hồi đã gửi xong:

```js
res.on("finish", () => log(`${req.method} ${req.originalUrl} ${res.statusCode}`));
next();
```

# Ví dụ

`bash code/run.sh` chạy các ví dụ rồi chạy test.

## Ví dụ mẫu (I Do): ba trang

@@code public/style.css

@@code app.js

- Dữ liệu đi qua `escape` trước khi vào HTML.
- Route `/team/:id` trả 404 khi không có người đó.
- Log nhận hàm `log` từ ngoài, nên test bắt được dòng log.

`serve.js` gọi server như các bài trước:

@@code serve.js

@@code main.js

@@out main.txt

Test chạy server ở cổng trống, gọi bằng `fetch` và so kết quả:

@@code app.test.js

`app.test.js` không so output vì dòng thời gian của `node --test` đổi mỗi lần.

## Cùng làm (We Do): trang theo tên

File đầy đủ: `we_do.js`.

`/about` và `/contact` dùng chung một route; tên khác thì 404.

```js
app.get("/:page", (req, res, ____) => {
  const text = Object.____(pages, req.params.page) ? pages[req.params.page] : undefined;
  if (!text) {
    ____();
    return;
  }
  res.send(text);
});
```

Gợi ý: vì sao không viết thẳng `pages[req.params.page]`?

Đáp án: `next`, `hasOwn`, `next`. Object thường có sẵn khóa kế thừa như `constructor`.

@@out we_do.txt

## Tự làm (You Do)

1. Đếm lượt xem mỗi đường dẫn thành công (`you_do_1.js`).
2. Chuyển `/about/` thành `/about` bằng 301 (`you_do_2.js`).
3. Trang 404 trả JSON ghi đường dẫn (`you_do_3.js`).

@@out you_do_1.txt

@@out you_do_2.txt

@@out you_do_3.txt

# Lỗi hay gặp

**Đặt log sau thư mục tĩnh** (`misconception_static_first.js`):

@@out misconception_static_first.txt

File tĩnh đã trả lời nên không có dòng log cho `/style.css`.

**Nhập sai tên file** (`broken_import.js`):

@@out broken_import.txt

Với ES module phải ghi đủ tên và đuôi `.js`.

Hai hiểu sai: đọc `res.statusCode` ngay trước `next()` rồi tưởng đó là mã cuối (luôn 200 lúc đó), và gọi `listen` ngay trong file tạo app nên test mở hai server.

# Tóm tắt

- Tạo app và mở cổng là hai việc.
- Log ở đầu chuỗi, ghi khi `finish`.
- Escape mọi dữ liệu vào HTML.
- Test qua HTTP thật trên cổng trống.

Bài tiếp theo: `006-rest-api`.
=====QUIZ
# Quiz: trang giới thiệu

Trả lời mà không mở lại bài.

1. Vì sao `createApp` không gọi `listen`?
2. Khi nào biết mã trạng thái cuối cùng?
3. Middleware log đặt ở đâu để thấy cả file tĩnh?
4. `listen(0)` làm gì?
5. `pages["constructor"]` trên object thường cho gì?
6. 301 khác 404 thế nào?
7. Test cần đóng gì sau khi chạy?
8. Vì sao truyền `log` vào `createApp`?

<details><summary>Đáp án gợi ý</summary>

1. Để test và file chạy dùng chung mà không mở cổng cố định.
2. Sự kiện `finish`.
3. Trước `express.static`.
4. Chọn cổng trống.
5. Một hàm kế thừa, không phải `undefined`. Sai thường gặp: `undefined`.
6. 301 báo đã chuyển chỗ, 404 là không có.
7. Server và các kết nối.
8. Để test bắt được dòng log.

</details>
