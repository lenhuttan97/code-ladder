# Quiz: Ép kiểu

1. Phân biệt chuyển đổi kiểu ngầm và chuyển đổi kiểu tường minh. Nêu ba hàm dùng cho chuyển đổi kiểu tường minh.
2. `"5" + 1` in gì? Tại sao không phải 6? Sửa code để kết quả là 6 thế nào?
3. `"5" - 1` in gì? `"5" * "2"` in gì? Tại sao kết quả khác `"5" + 1`?
4. `Number("abc")` trả về gì? `Number("")` trả về gì? `Number(null)` trả về gì? `Number(undefined)` trả về gì?
5. `Boolean(0)`, `Boolean("")`, `Boolean(null)`, `Boolean("0")` lần lượt trả về gì?
6. **Đoán output.**
   ```js
   let input = "25";
   let age = Number(input);
   console.log(typeof input);
   console.log(typeof age);
   console.log(age + 1);
   ```
   Màn hình in ra gì?
7. **Tìm lỗi.**
   ```js
   "10".toFixed(2);
   ```
   Node.js báo gì? Vì sao? Sửa thế nào?
8. Một bạn nói: "`"5" + 1` cho `6` vì JavaScript tự ép kiểu số." Đúng hay sai? Giải thích.
9. **Đoán output.**
   ```js
   console.log(Number("abc"));
   console.log(NaN + 1);
   ```
   Màn hình in ra gì? Tại sao không báo lỗi?
10. `Boolean("0")` và `Boolean(0)` lần lượt trả về gì? Tại sao khác nhau?

<details>
<summary>Đáp án gợi ý</summary>

1. Chuyển đổi kiểu tường minh là lập trình viên chủ động dùng hàm (`String()`, `Number()`, `Boolean()`) để đổi kiểu. Chuyển đổi kiểu ngầm là JavaScript tự đổi kiểu khi áp dụng toán tử cho giá trị sai kiểu, diễn ra lặng lẽ.
2. `"5" + 1` in `"51"`, vì khi `+` có một chuỗi, JavaScript nối chuỗi (chuyển `1` thành `"1"`), không phải cộng số. Sửa: `Number("5") + 1` cho `6`.
3. `"5" - 1` in `4`; `"5" * "2"` in `10`. `-` và `*` chỉ có ý nghĩa với số, nên JavaScript chuyển `"5"` thành số trước. Khác `"5" + 1` vì `+` với chuỗi là nối chuỗi.
4. `Number("abc")` → `NaN` (chuyển đổi thất bại, không báo lỗi); `Number("")` → `0`; `Number(null)` → `0`; `Number(undefined)` → `NaN`.
5. `Boolean(0)` → `false`; `Boolean("")` → `false`; `Boolean(null)` → `false`; `Boolean("0")` → `true` (chuỗi không rỗng đều là true, kể cả `"0"`). Đáp án sai thường gặp: nghĩ `"0"` thành `false`.
6. In bốn dòng:
   ```text
   string
   number
   26
   ```
   (`input` vẫn là chuỗi nên `typeof` là `string`; `age` là số nên `number`; `age + 1` là `26`.)
7. `TypeError: "10".toFixed is not a function`, vì `.toFixed()` là hàm của số, `"10"` là chuỗi. Sửa: `Number("10").toFixed(2)`.
8. Sai. `"5" + 1` cho `"51"` (nối chuỗi), không phải `6`. JavaScript tự ép kiểu nhưng theo quy tắc nối chuỗi khi có một chuỗi trong `+`. Để ra `6` phải dùng `Number("5") + 1`.
9. In hai dòng:
   ```text
   NaN
   NaN
   ```
   `Number("abc")` trả về `NaN` (không báo lỗi), và mọi phép tính với `NaN` đều cho `NaN`.
10. `Boolean("0")` → `true`; `Boolean(0)` → `false`. `"0"` là chuỗi không rỗng nên là `true`; `0` là giá trị falsy nên là `false`.

</details>
