# Quiz: CSS

1. Kể bốn lớp của box model từ trong ra ngoài.
2. `padding` và `margin` khác nhau thế nào? Nền của hộp phủ tới đâu?
3. **Tính.** `width: 300px; padding: 10px; border: 2px solid`. Rộng thật bao nhiêu, khi mặc định và khi `border-box`?
4. Vì sao nên dùng class thay cho id để đặt kiểu?
5. **Đoán kết quả.** CSS có `.a { color: red; }` rồi `p { color: blue; }`. `<p class="a">` màu gì?
6. Trong `cascade.html`, làm sao cho "Cà phê" thành đỏ mà không sửa quy tắc cũ, không dùng id?
7. `body { color: gray; border: 1px solid; }`. Thẻ `<p>` bên trong có màu xám không, có viền không?
8. **Tìm lỗi.** `<p class=".note">` và `.note { color: gray; }`. Vì sao không xám?
9. **Tìm lỗi.** Bạn thêm `font-size: 20px` nhưng chữ không đổi. Nêu cách dùng Inspect để tìm nguyên nhân.
10. Viết CSS cho mọi phần tử có class `card`: nền trắng, viền xám 1px, đệm 12px.

<details>
<summary>Đáp án gợi ý</summary>

1. Nội dung, padding, border, margin.
2. Padding nằm trong viền, margin nằm ngoài. Nền phủ nội dung và padding (và phần dưới viền), không phủ margin.
3. Mặc định: 300 + 20 + 4 = 324px. `border-box`: 300px. Sai thường gặp: chỉ cộng một bên.
4. Dùng lại được cho nhiều phần tử, và dễ ghi đè vì ít cụ thể hơn.
5. Đỏ. Class cụ thể hơn thẻ, dù `p` viết sau. Sai thường gặp: xanh.
6. Thêm cuối phần `style` một quy tắc `.price { color: red; }` (ngang nhau, viết sau thắng). "Trà" vẫn xanh lá vì id thắng.
7. Có màu xám (thừa kế), không có viền.
8. HTML không viết dấu chấm: `class="note"`.
9. Xem khung Styles: quy tắc bị gạch ngang thì có quy tắc khác thắng; không thấy quy tắc thì selector sai hoặc file chưa nối.
10. `.card { background: #ffffff; border: 1px solid #cccccc; padding: 12px; }`.

</details>
