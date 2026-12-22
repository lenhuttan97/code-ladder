# Quiz: Map và Set

Trả lời mà không mở lại bài.

1. Nêu hai điểm `Map` hơn object khi làm bảng tra.
2. Chọn cấu trúc: (a) thông tin một sản phẩm; (b) số lần đăng nhập theo `userId`; (c) các email đã gửi, để không gửi lại.
3. Đoán kết quả:

   ```js
   const m = new Map();
   m.set('1', 'a');
   m.set(1, 'b');
   console.log(m.size, m.get('1'));
   ```

4. Viết một biểu thức cho biết mảng `ids` có phần tử trùng hay không.
5. `counts.set(word, counts.get(word) + 1)` cho `NaN`. Sửa.
6. `map.get({ id: 5 })` trả về `undefined` dù đã `set({ id: 5 }, ...)`. Vì sao?
7. API trả về `{}` khi bạn gửi `JSON.stringify(map)`. Sửa thế nào?
8. Khi nào `WeakMap` tốt hơn `Map`?

<details><summary>Đáp án gợi ý</summary>

1. Khóa kiểu bất kỳ; có `size`; không có khóa kế thừa; giữ thứ tự thêm.
2. (a) object; (b) `Map`; (c) `Set`.
3. `2 a`.
4. `new Set(ids).size !== ids.length`.
5. `(counts.get(word) ?? 0) + 1`.
6. Hai object khác nhau; `Map` so theo danh tính.
7. `JSON.stringify(Object.fromEntries(map))` khi khóa là chuỗi, hoặc `[...map]`.
8. Khi gắn dữ liệu vào object mà vòng đời do nơi khác quản lý, để không giữ nó lại trong bộ nhớ.

</details>
