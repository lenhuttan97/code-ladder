# Quiz: DOM

1. DOM là gì? Sửa DOM có làm thay đổi file HTML không?
2. `defer` làm gì? Thiếu nó thì hay gặp lỗi nào?
3. `querySelector` và `querySelectorAll` trả về gì khi không tìm thấy phần tử nào?
4. Kể ba bước để thêm một dòng mới vào danh sách.
5. Vì sao nên gắn class bằng `classList` rồi viết kiểu trong CSS?
6. **Đoán kết quả.** Trang có hai `.item`.
   ```js
   const items = document.querySelectorAll(".item");
   const extra = document.createElement("p");
   extra.className = "item";
   document.body.append(extra);
   console.log(items.length, document.querySelectorAll(".item").length);
   ```
7. **Tìm lỗi.** `document.querySelector("price").textContent = "10"` báo `Cannot set properties of null`, dù trang có `<p class="price">`.
8. **Tìm lỗi.** `document.querySelectorAll("li").textContent = "x"` không báo lỗi mà trang cũng không đổi. Vì sao?
9. Trang hiện tên người dùng bằng `el.innerHTML = userName`. Nguy hiểm ở đâu, sửa thế nào?
10. Viết code tạo một `<ul>` từ mảng `["An", "Bình"]` và gắn vào `document.body`.

<details>
<summary>Đáp án gợi ý</summary>

1. Cây object trong bộ nhớ, dựng từ HTML. Không; tải lại trang là về như cũ.
2. Chờ dựng xong cây mới chạy script. Thiếu thì `querySelector` trả về `null`, gây `TypeError`.
3. `null`; danh sách rỗng (`length` là 0).
4. `createElement`, đặt `textContent`, `append`.
5. Kiểu dáng nằm một chỗ trong CSS, đổi mà không đụng vào code.
6. `2 3`. Danh sách lấy từ trước không tự dài ra. Sai thường gặp: `3 3`.
7. Thiếu dấu chấm: `".price"`.
8. Lệnh chỉ gắn thêm một thuộc tính vào object danh sách. Phải lặp qua từng phần tử.
9. Tên có thể chứa HTML kèm code và code đó sẽ chạy (XSS). Dùng `textContent`.
10. ```js
    const list = document.createElement("ul");
    for (const name of ["An", "Bình"]) {
      const item = document.createElement("li");
      item.textContent = name;
      list.append(item);
    }
    document.body.append(list);
    ```

</details>
