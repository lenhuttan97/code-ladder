# Quiz: Sự kiện

1. `addEventListener("click", save)` và `addEventListener("click", save())` khác nhau thế nào?
2. Vì sao nên nghe `submit` trên form thay vì `click` trên nút Gửi?
3. `event.preventDefault()` trong hàm `submit` chặn việc gì?
4. `event.target` là gì? Cho một ví dụ cần tới nó.
5. Đổi `input.value = "x"` bằng code thì sự kiện `input` có xảy ra không?
6. **Đoán kết quả.** Ô `type="number"` đang có `5`. `input.value + 1` cho gì?
7. **Tìm lỗi.** Trang chào sai tên: luôn hiện tên lúc mở trang.
   ```js
   const name = document.querySelector("#name").value;
   button.addEventListener("click", () => alert(name));
   ```
8. **Tìm lỗi.** Trong form có nút "Xem mật khẩu". Bấm vào thì form bị gửi đi. Vì sao, sửa thế nào?
9. Viết code: gõ vào `#text` thì `#left` hiện số ký tự còn lại, tối đa 50.
10. Trong ví dụ đặt nước, vì sao giữ `cups` trong biến thay vì đọc số từ `#count` mỗi lần?

<details>
<summary>Đáp án gợi ý</summary>

1. Cái đầu đưa hàm, chạy khi bấm. Cái sau gọi hàm ngay và đưa kết quả của nó, thường là `undefined`.
2. Người dùng còn gửi form bằng phím Enter; `submit` bắt được mọi cách.
3. Việc trình duyệt gửi dữ liệu và tải lại trang.
4. Phần tử nơi sự kiện xảy ra. Ví dụ nhiều nút dùng chung một hàm và cần biết nút nào được bấm.
5. Không. Phải tự gọi hàm cập nhật.
6. `"51"`. Sai thường gặp: `6`. `value` là chuỗi dù ô là kiểu số.
7. Đọc `.value` bên trong hàm xử lý.
8. Nút trong form mặc định là `type="submit"`. Ghi `type="button"`.
9. ```js
   const text = document.querySelector("#text");
   text.addEventListener("input", () => {
     document.querySelector("#left").textContent = 50 - text.value.length;
   });
   ```
10. Trang chỉ để hiện. Biến giữ đúng kiểu số, và chỗ hiện đổi cách viết ("2 ly") thì code vẫn chạy.

</details>
