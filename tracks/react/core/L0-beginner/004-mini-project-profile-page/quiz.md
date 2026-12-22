# Quiz: Mini-project trang giới thiệu

1. Kể bốn bước làm trang theo thứ tự. Vì sao HTML xong hẳn rồi mới viết CSS?
2. Bản vẽ điện thoại và máy tính giúp gì cho việc viết media query?
3. Vì sao `<h1>` và `<p>` trong `.intro` được bọc trong một `<div>`?
4. `max-width: 900px; margin: 0 auto;` làm gì trên màn hình 1400px? Trên màn hình 360px?
5. `placeholder` và `<label>` khác nhau thế nào? Vì sao không thay được cho nhau?
6. **Đoán kết quả.** `.intro { display: grid; }` không ghi cột, có hai con. Chúng xếp thế nào?
7. **Tìm lỗi.** Trang có `h1`, rồi tên từng dự án là `h1`, vì "muốn chữ to". Sửa thế nào mà chữ vẫn to?
8. **Tìm lỗi.** Trên điện thoại trang cuộn ngang được một chút. Kể cách tìm phần tử gây ra.
9. Nêu ba thứ nên kiểm tra trước khi đưa trang cho người khác xem mà chương trình kiểm tra không biết được.

<details>
<summary>Đáp án gợi ý</summary>

1. Vẽ, HTML, CSS cho điện thoại, media query. Có đủ nội dung mới biết cần những hộp nào, đỡ phải sửa lại.
2. Chỉ ra đúng những chỗ khác nhau; mỗi chỗ là một quy tắc trong media query.
3. Để `.intro` có đúng hai con trực tiếp: ảnh và phần chữ.
4. 1400px: nội dung rộng 900px, nằm giữa. 360px: rộng theo màn hình, không tràn.
5. `placeholder` biến mất khi gõ; `label` luôn hiện, bấm được, và máy đọc màn hình đọc được.
6. Xếp chồng, một cột. Sai thường gặp: nghĩ grid tự chia hai cột.
7. Dùng `<h2>` hoặc `<h3>`, rồi đặt `font-size` bằng CSS.
8. Mở Inspect ở bề rộng 360px, rê qua từng phần tử, tìm cái rộng hơn trang; thường là `width` cứng hoặc ảnh không có `max-width: 100%`.
9. Ví dụ: nội dung có dễ hiểu không, màu chữ có đọc được không, có lộ thông tin riêng không, đi bằng phím Tab có được không.

</details>
