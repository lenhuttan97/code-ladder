# Quiz: Bố cục

1. `display: flex` đặt lên phần tử nào, và tác động lên những phần tử nào?
2. Khi nào chọn Flexbox, khi nào chọn Grid?
3. `grid-template-columns: 1fr 2fr` trên hộp rộng 300px, không có `gap`. Mỗi cột rộng bao nhiêu?
4. Viết CSS để ba nút nằm một hàng, cách nhau 8px, dồn vào giữa.
5. Mobile-first nghĩa là viết kiểu theo thứ tự nào?
6. **Đoán kết quả.** Kiểu gốc 1 cột; `min-width: 600px` là 2 cột; `min-width: 900px` là 3 cột, viết theo thứ tự đó. Trang rộng 700px và 1000px có mấy cột?
7. **Đoán kết quả.** Vẫn vậy nhưng đảo: khối 900px viết trước, khối 600px viết sau. Trang rộng 1000px có mấy cột?
8. **Tìm lỗi.** Trang đẹp trên máy tính nhưng chữ bé tí trên điện thoại thật. Kiểm tra gì đầu tiên?
9. **Tìm lỗi.** `.photo { width: 600px; }` làm điện thoại cuộn ngang. Sửa mà màn hình lớn vẫn thấy ảnh 600px.
10. `<nav>` nằm trong `.top` có `display: flex`. Vì sao các link trong `<nav>` không nhận `gap` của `.top`?

<details>
<summary>Đáp án gợi ý</summary>

1. Đặt lên cha, tác động lên các con trực tiếp.
2. Một hàng (hoặc một cột): Flexbox. Nhiều hàng nhiều cột thẳng nhau: Grid.
3. 100px và 200px.
4. `.buttons { display: flex; justify-content: center; gap: 8px; }`, đặt trên hộp chứa ba nút.
5. Kiểu cho màn hình nhỏ trước, không điều kiện; rồi `min-width` tăng dần ở dưới.
6. 700px: 2 cột. 1000px: 3 cột.
7. 2 cột. Cả hai khối đều đúng, cái viết sau thắng. Sai thường gặp: 3 cột.
8. Thẻ `<meta name="viewport" …>` trong `<head>`.
9. `width: 100%; max-width: 600px;`.
10. Các link là cháu, không phải con trực tiếp. `<nav>` phải tự có `display: flex` và `gap`.

</details>
