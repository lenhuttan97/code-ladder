# Quiz: So sánh và logic

1. Phân biệt `==` và `===`. Tại sao nên dùng `===` và tránh `==`? (hiểu lầm)
2. `0 == ''` trả về gì? Tại sao không phải `false`? (hiểu lầm)
3. `'5' === 5` trả về gì? Tại sao không phải `true`? (hiểu lầm)
4. `NaN === NaN` trả về gì? Tại sao? (hiểu lầm)
5. `true && false`, `true || false`, `!true` lần lượt trả về gì?
6. `0 || 10` trả về gì? `0 ?? 10` trả về gì? Chúng khác nhau ở đâu? (hiểu lầm)
7. `Boolean(0)`, `Boolean('')`, `Boolean(null)`, `Boolean(undefined)`, `Boolean(NaN)` lần lượt trả về gì?
8. **Đoán output.**
   ```js
   console.log(5 >= 5);
   console.log(null === undefined);
   console.log(0 == undefined);
   ```
   Màn hình in ra gì?
9. **Đoán output.**
   ```js
   console.log('' || 'x');
   console.log('' ?? 'x');
   ```
   Màn hình in ra gì? (lưu ý dòng hai)
10. **Đoán output.**
    ```js
    console.log(null ?? 5);
    console.log(0 ?? 5);
    console.log(undefined || 5);
    ```
    Màn hình in ra gì? Giải thích ngắn vì sao `??` và `||` khác nhau trên `0`.

<details>
<summary>Đáp án gợi ý</summary>

1. `==` so sánh lỏng (ép kiểu), `===` so sánh chặt (cùng giá trị cùng kiểu).
   `0 == ''` là `true` nhưng `0 === ''` là `false`. Nên dùng `===` để tránh bẫy
   ép kiểu. Đáp án sai thường gặp: cho hai toán tử giống nhau.
2. `true`. `==` ép kiểu: `Number('')` là `0`, nên `0 == ''` trở thành
   `0 == 0`, kết quả `true`. Không phải vì chuỗi rỗng "falsy" đơn thuần.
   Đáp án sai thường gặp: `false`.
3. `false`. `===` yêu cầu cùng kiểu, chuỗi `'5'` khác số `5`. Đáp án sai:
   `true`.
4. `false`. `NaN` không bằng bất cứ gì, kể cả chính nó. Đáp án sai: `true`.
5. `false`, `true`, `false`.
6. `0 || 10` → `10` (vì `0` falsy); `0 ?? 10` → `0` (vì `0` không phải
   `null`/`undefined`). Khác nhau: `||` bị lừa bởi `0` falsy, `??` không.
   Đáp án sai: nghĩ cả hai đều `10` hoặc đều `0`.
7. `false`, `false`, `false`, `false`, `false`. (tất cả là falsy)
8. In ba dòng:
   ```text
   true
   false
   false
   ```
   (`5 >= 5` là `true`; `null === undefined` là `false`; `0 == undefined` là
   `false` vì `undefined` chỉ lỏng với `null`, không với `0`.) Đáp án sai:
   nghĩ `0 == undefined` là `true`.
9. In hai dòng:
   ```text
   x

   ```
   (`'' || 'x'` là `'x'` vì chuỗi rỗng falsy; `'' ?? 'x'` là chuỗi rỗng vì
   chuỗi rỗng không phải `null`/`undefined`.) Đáp án sai: nghĩ dòng hai là
   `'x'`.
10. In ba dòng:
    ```text
    5
    0
    5
    ```
    (`null ?? 5` → `5` vì `null` là nullish; `0 ?? 5` → `0` vì `0` không
    nullish; `undefined || 5` → `5` vì `undefined` falsy.) Giải thích: `||`
    xem `0` là falsy nên lấy bên phải, còn `??` chỉ xem `null`/`undefined` là
    "trống" nên giữ `0`.

</details>
