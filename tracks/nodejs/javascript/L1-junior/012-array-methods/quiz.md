# Quiz: Phương thức mảng

1. Chia hai nhóm: `slice`, `splice`, `sort`, `toSorted`, `push`, `concat`, `reverse`, `join`. Nhóm nào sửa mảng gốc?
2. `[1, 2, 3, 4, 5].slice(1, 3)` và `.slice(-2)` cho gì?
3. `splice(2, 0, "x")` làm gì? Trả về gì?
4. `find` và `includes` khác nhau ở đầu vào và kết quả thế nào?
5. Hàm so sánh trả về số âm nghĩa là gì?
6. **Đoán output.**
   ```js
   const a = [5, 1, 4];
   const b = a.sort((x, y) => x - y);
   console.log(a, a === b);
   ```
7. **Đoán output.**
   ```js
   const a = ["a", "b", "c", "d"];
   const r = a.splice(1, 2);
   console.log(r.join(""), a.join(""));
   ```
8. **Tìm lỗi.** `[2, 11, 1].sort()` cho `[1, 11, 2]`. Sửa.
9. **Tìm lỗi.** `if (items.indexOf("a"))` bỏ sót khi `"a"` ở đầu mảng. Vì sao? Viết lại.
10. Sắp mảng `[{name: "Hoa", age: 20}, ...]` theo tuổi giảm dần, không sửa mảng gốc.

<details>
<summary>Đáp án gợi ý</summary>

1. Sửa gốc: `splice`, `sort`, `push`, `reverse`.
2. `[2, 3]`; `[4, 5]`.
3. Chèn `"x"` tại vị trí 2, không xóa gì; trả về mảng rỗng.
4. `includes` nhận giá trị, trả về đúng/sai. `find` nhận hàm, trả về phần tử hoặc `undefined`.
5. `a` đứng trước `b`.
6. `[ 1, 4, 5 ] true`: `sort` sửa gốc và trả về chính nó.
7. `bc ad`.
8. `sort((a, b) => a - b)`.
9. Vị trí 0 là giá trị "sai" trong `if`, còn `-1` lại là "đúng". Dùng `items.includes("a")`.
10. `people.toSorted((a, b) => b.age - a.age)`.

</details>
