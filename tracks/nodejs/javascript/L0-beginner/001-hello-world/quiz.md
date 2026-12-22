# Quiz: Chào JavaScript

1. Lệnh nào kiểm tra phiên bản Node.js đã cài? Lệnh nào chạy file `hello.js`?
2. Node.js là gì? Nó khác chạy JavaScript trong trình duyệt web ở điểm nào?
3. Vì sao phải dùng `console.log(...)` thay vì `alert(...)` khi chạy file `.js`
   bằng `node`? `alert` có chạy trong Node.js không?
4. Hàm `console.log(...)` làm gì? Dấu nháy quanh chuỗi có được in ra màn hình
   không?
5. Node.js chạy các lệnh trong file `.js` theo thứ tự nào? Dấu `;` dùng để làm
   gì?
6. **Đoán output.** File `test.js` có hai dòng:
   ```js
   console.log("Xin chào");
   console.log("Tạm biệt");
   ```
   Khi gõ `node test.js`, màn hình in ra gì?
7. **Tìm lỗi.** File `chao.js` chứa dòng `console.log("Xin chào)` (thiếu
   dấu nháy đóng). Node.js báo loại lỗi nào? Sửa thế nào?
8. Bạn gõ `console.lag("Hello")`. Node.js báo gì? Vì sao lỗi này khác lỗi
   thiếu dấu nháy đóng?
9. Bạn dùng `alert("Xin chào")` trong file `.js` rồi chạy bằng `node`. Chuyện
   gì xảy ra? Sửa thế nào?
10. Trên trang tải Node.js có bản ghi chữ LTS. Chữ đó cho biết điều gì, và cài
    xong bạn làm gì để biết máy đã nhận Node.js?

<details>
<summary>Đáp án gợi ý</summary>

1. Kiểm tra: `node --version`. Chạy file: `node hello.js`.
2. Node.js là chương trình cho phép chạy JavaScript ngoài trình duyệt, trực
   tiếp trên máy tính (dùng engine V8 của Chrome). Trong trình duyệt JavaScript
   chạy cùng trang web và có các hàm như `alert`; Node.js không có `alert`.
   Đáp án sai thường gặp: coi Node.js là một ngôn ngữ lập trình.
3. `alert` chỉ có trong trình duyệt web, không tồn tại trong Node.js, nên
   chạy bằng `node` báo `ReferenceError: alert is not defined`. Phải dùng
   `console.log`. Đáp án sai thường gặp: nghĩ `alert` cũng chạy trong Node.js.
4. `console.log(...)` in giá trị của các đối số ra màn hình console. Dấu nháy
   không được in ra, nó chỉ đánh dấu chỗ chuỗi bắt đầu và kết thúc.
5. Node.js đọc file từ trên xuống dưới, chạy từng lệnh một, xong lệnh này mới
   sang lệnh kế tiếp. Dấu `;` đánh dấu hết một câu lệnh.
6. In hai dòng:
   ```text
   Xin chào
   Tạm biệt
   ```
7. `SyntaxError: Invalid or unexpected token`, vì chuỗi mở bằng `"` nhưng
   không có `"` đóng. Sửa: `console.log("Xin chào");`.
8. `TypeError: console.lag is not a function`, vì `console` có sẵn nhưng không
   có hàm `lag`; tên phải viết đúng từng chữ. Lỗi thiếu nháy đóng là
   `SyntaxError` (lỗi cú pháp, phát hiện trước khi chạy), còn lỗi sai tên
   hàm là `TypeError` (lỗi lúc chạy).
9. Báo `ReferenceError: alert is not defined`, vì `alert` không có trong
   Node.js. Sửa: đổi thành `console.log("Xin chào");`.
10. LTS (Long Term Support) là bản được sửa lỗi trong thời gian dài, hợp để học
    và làm dự án. Kiểm tra bằng cách mở terminal mới và gõ `node --version`; máy
    in ra số phiên bản là được.

</details>
