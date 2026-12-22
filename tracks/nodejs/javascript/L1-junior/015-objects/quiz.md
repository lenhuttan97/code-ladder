# Quiz: Object

1. Object hơn mảng `["Lan", 20]` ở điểm nào? Khi nào mảng vẫn hợp?
2. `user.key` và `user[key]` khác nhau thế nào?
3. `this` trong `cart.total()` là gì? Ai quyết định?
4. `Object.keys`, `values`, `entries` của `{ a: 1, b: 2 }`?
5. **Đoán output.**
   ```js
   const a = { n: 1 };
   const b = a;
   b.n = 5;
   delete b.x;
   console.log(a, "x" in a);
   ```
6. **Đoán output.**
   ```js
   const o = { count: 0 };
   console.log(o.count || 10, o.count ?? 10);
   ```
7. **Tìm lỗi.** `Cannot read properties of undefined (reading 'city')`. Cái gì `undefined`: `city` hay thứ đứng trước nó?
8. **Tìm lỗi.** Đếm món ra `{ item: NaN }`. Hai lỗi là gì?
9. Đặt `?.` ở mọi nơi cho khỏi lỗi có phải ý hay không?
10. Từ `[{ id: 1, name: "A" }, { id: 2, name: "B" }]`, tạo object tra theo `id`.

<details>
<summary>Đáp án gợi ý</summary>

1. Tên nói lên nghĩa, đổi thứ tự không hỏng. Mảng hợp với dãy các thứ cùng loại.
2. `.key` là thuộc tính tên "key"; `[key]` là thuộc tính có tên nằm trong biến `key`.
3. `cart`, object đứng trước dấu chấm lúc **gọi**.
4. `["a","b"]`, `[1,2]`, `[["a",1],["b",2]]`.
5. `{ n: 5 } false`.
6. `10 0`. `||` thay mọi giá trị "sai" kể cả 0; `??` chỉ thay `null` và `undefined`.
7. Thứ đứng trước `city`.
8. Dùng `counts.item` thay vì `counts[item]`, và thiếu giá trị ban đầu nên `undefined + 1` là `NaN`.
9. Không. Nó giấu dữ liệu thiếu mà đáng lẽ phải có; chỉ dùng khi thiếu là hợp lệ.
10. ```js
    const byId = {};
    for (const user of users) {
      byId[user.id] = user;
    }
    ```

</details>
