title: File tĩnh và template
+ https://expressjs.com/en/starter/static-files.html  # express.static, tiền tố đường dẫn, dùng đường dẫn tuyệt đối
+ https://expressjs.com/en/guide/migrating-5.html  # dotfiles mặc định bị bỏ qua
+ https://expressjs.com/en/api.html  # app.engine, res.render

# Mục tiêu

Sau bài này, người học làm được:

1. Phục vụ HTML, CSS bằng `express.static`.
2. Gắn thư mục tĩnh dưới một tiền tố và đặt cache.
3. Dùng đường dẫn tuyệt đối để không phụ thuộc thư mục chạy.
4. Chèn dữ liệu vào HTML mà không để lọt mã.

# Giải thích

Nhiều thứ không cần code xử lý: file CSS, ảnh, trang HTML cố định. `express.static(thư_mục)` là middleware gửi file trong thư mục đó; không thấy file thì gọi `next()`.

```js
app.use(express.static(path.join(import.meta.dirname, "public")));
app.use("/assets", express.static(publicDir, { maxAge: "1h" }));
```

`GET /css/site.css` đọc `public/css/site.css`. Tên thư mục `public` không nằm trong URL.

**Template** là HTML có chỗ trống để điền dữ liệu lúc chạy. Express cho đăng ký một "engine"; thư viện thường dùng có EJS, Pug. Bài này tự viết engine vài dòng để thấy nó làm gì.

# Ví dụ

`bash code/run.sh`. Thư mục tĩnh:

@@code public/index.html

@@code public/css/site.css

## Ví dụ mẫu (I Do): trang chủ và API

`public/.secret` là một file giả chứa `SECRET=do-not-serve`.

@@code app.js

`serve.js` gọi server như các bài trước:

@@code serve.js

@@out app.txt

- `/` tự trả `index.html`.
- Cùng file đọc được dưới hai đường dẫn.
- `.secret` trả 404: từ Express 5, file bắt đầu bằng dấu chấm mặc định không được phục vụ. Dù vậy đừng để bí mật trong thư mục tĩnh.
- `/..%2fapp.js` (tức `/../app.js`, mã hóa để `fetch` không tự rút gọn) không thoát ra ngoài được thư mục.

## Cùng làm (We Do): đặt tiền tố

File đầy đủ: `we_do.js`.

```js
app.use("____", express.static(path.join(import.meta.____, "public")));
```

Cần CSS ở `/static/css/site.css`. Đáp án: `/static`, `dirname`.

@@out we_do.txt

## Tự làm (You Do)

1. Engine `.tpl` thay `{{name}}`, có **escape** (`you_do_1.js`, file `views/hello.tpl`).
2. Đặt `maxAge` một ngày, gọi lại với `If-None-Match` và xem mã (`you_do_2.js`).
3. Tắt `index.html` tự động và thêm trang 404 cuối cùng (`you_do_3.js`).

@@code views/hello.tpl

@@code you_do_1.js

@@out you_do_1.txt

Tham số `<script>` thành chữ vô hại. Bỏ `escape` là trình duyệt sẽ chạy nó (lỗ hổng XSS).

@@out you_do_2.txt

304 nghĩa là "bản bạn đang có vẫn đúng", không gửi lại nội dung.

@@out you_do_3.txt

# Lỗi hay gặp

**Đường dẫn tương đối** (`misconception_relative.js`):

@@code misconception_relative.js

@@out misconception_relative.txt

`"public"` được tính từ thư mục bạn đứng khi chạy `node`, không phải thư mục chứa file. Dùng `import.meta.dirname`.

**Gọi thiếu thư mục** (`broken_no_path.js`):

@@out broken_no_path.txt

Hai hiểu sai nữa: nghĩ URL phải có `public/`, và đặt file do người dùng tải lên vào thư mục tĩnh (họ có thể tải lên một trang HTML độc hại và được phục vụ từ tên miền của bạn).

# Tóm tắt

- `express.static` gửi file, không thấy thì đi tiếp.
- Luôn dùng đường dẫn tuyệt đối.
- File dấu chấm bị bỏ qua, nhưng đừng để bí mật ở đó.
- Dữ liệu chèn vào HTML phải escape.

Bài tiếp theo: `005-project-hello-pages`.
=====QUIZ
# Quiz: file tĩnh và template

Trả lời mà không mở lại bài.

1. File `public/img/a.png` có URL nào?
2. `express.static` không thấy file thì sao?
3. Vì sao dùng `import.meta.dirname`?
4. Gắn thư mục dưới `/assets` thế nào?
5. `GET /.env` trong thư mục tĩnh trả gì theo mặc định?
6. 304 nghĩa là gì?
7. Chèn tên người dùng vào HTML cần gì?
8. Vì sao không để file tải lên trong `public`?

<details><summary>Đáp án gợi ý</summary>

1. `/img/a.png`. Sai thường gặp: `/public/img/a.png`.
2. Gọi `next()`.
3. Đường dẫn không đổi theo thư mục chạy.
4. `app.use("/assets", express.static(dir))`.
5. 404.
6. Bản đã lưu còn đúng.
7. Escape.
8. Có thể bị phục vụ như trang thật của bạn.

</details>
