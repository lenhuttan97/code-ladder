# Quiz: HTML

1. Trong `<a href="#menu">Menu</a>`, đâu là thẻ mở, thẻ đóng, thuộc tính, nội dung?
2. `<head>` và `<body>` khác nhau thế nào? `<title>` nằm ở đâu và hiện ở đâu?
3. Khi nào dùng `<ol>` thay cho `<ul>`?
4. Viết HTML cho một ô nhập số điện thoại có nhãn, bắt buộc điền, gửi đi với tên `phone`.
5. `alt` của ảnh dùng để làm gì? Khi nào để trống?
6. Vì sao không nên dùng `<h1>` cho mọi dòng chữ muốn in to?
7. **Đoán kết quả.** Form có `<input id="a" value="1">` và `<input name="b" value="2">`. Dữ liệu gửi đi gồm gì?
8. **Tìm lỗi.** `<label>Email</label><input id="email" name="email">`. Bấm vào chữ "Email" thì sao? Sửa.
9. **Tìm lỗi.** Từ giữa trang trở xuống, mọi chữ đều in đậm. Bạn tìm gì trong HTML?
10. `<a href="#lien-he">` bấm vào không đi đâu cả. Nguyên nhân có thể là gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `<a …>`; `</a>`; `href="#menu"`; chữ `Menu`.
2. `head` chứa thông tin về trang, `body` chứa phần nhìn thấy. `title` ở trong `head`, hiện trên thẻ trình duyệt.
3. Khi thứ tự có ý nghĩa, như các bước.
4. `<label for="phone">Số điện thoại</label><input id="phone" name="phone" type="tel" required>`. Thiếu `for`, `id` hoặc `name` là chưa đủ.
5. Thay cho ảnh khi không thấy được ảnh. Để `alt=""` khi ảnh chỉ trang trí.
6. Tiêu đề cho biết cấu trúc trang. Muốn chữ to thì dùng CSS.
7. Chỉ `b=2`. Sai thường gặp: cả hai; ô thiếu `name` không được gửi.
8. Không có gì xảy ra. Sửa: `<label for="email">`.
9. Một thẻ `<strong>` hoặc `<b>` chưa đóng, ở ngay chỗ bắt đầu đậm.
10. Trên trang không có phần tử nào mang `id="lien-he"`, hoặc id viết khác.

</details>
