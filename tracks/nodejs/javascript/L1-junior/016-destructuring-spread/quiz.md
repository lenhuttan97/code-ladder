# Quiz: Destructuring và spread

1. Tách object dựa vào gì, tách mảng dựa vào gì?
2. Viết một dòng lấy `title` từ `book`, đặt tên biến là `name`, mặc định `"không tên"`.
3. `...` làm gì ở vế trái và ở vế phải dấu `=`?
4. `{ ...a, x: 1 }` và `{ x: 1, ...a }` khác nhau khi nào?
5. **Đoán output.**
   ```js
   const { a = 1, b = 2 } = { a: null, b: undefined };
   console.log(a, b);
   ```
6. **Đoán output.**
   ```js
   const [x, , ...rest] = [1, 2, 3, 4];
   console.log(x, rest);
   ```
7. Sao chép nông là gì? Cho một ví dụ gây lỗi.
8. **Tìm lỗi.** `users.map((u) => { id: u.id })` ra `undefined`. Sửa.
9. **Tìm lỗi.** `const copy = { ...order }; copy.items.push("x")` làm đơn gốc đổi theo. Viết lại một dòng để thêm món mà không sửa gốc.
10. Xóa phần tử có `id` 3 khỏi mảng object, trả về mảng mới. Cần spread không?

<details>
<summary>Đáp án gợi ý</summary>

1. Tên thuộc tính; vị trí.
2. `const { title: name = "không tên" } = book;`
3. Gom phần còn lại; trải các phần tử hay thuộc tính ra.
4. Khi `a` có sẵn `x`: bản đầu cho 1, bản sau cho `a.x`.
5. `null 2`. Mặc định chỉ áp dụng cho `undefined`.
6. `1 [ 3, 4 ]`.
7. Chỉ chép lớp ngoài; mảng hay object bên trong vẫn dùng chung.
8. `(u) => ({ id: u.id })`.
9. `const copy = { ...order, items: [...order.items, "x"] };`
10. `items.filter((item) => item.id !== 3)`; không cần.

</details>
