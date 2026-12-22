# Quiz: So sánh và logic

1. Phân biệt `==` và `===`. Tại sao nên dùng `===` và tránh `==`?
2. `0 == ''` trả về gì? Vì sao?
3. `'5' === 5` trả về gì? Muốn so hai giá trị này như hai số thì viết thế nào?
4. Biến `x` có thể đang là `NaN`. Viết biểu thức kiểm tra điều đó. Vì sao
   `x === NaN` không dùng được?
5. `true && false`, `true || false`, `!true` lần lượt trả về gì?
6. `0 || 10` trả về gì? `0 ?? 10` trả về gì? Chúng khác nhau ở đâu?
7. Trong các giá trị `0`, `'0'`, `''`, `' '`, `null`, `NaN`, `-1`, giá trị nào là
   truthy?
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
   Màn hình in ra gì?
10. **Tìm lỗi.** Khách đặt âm lượng `0` (tắt tiếng) nhưng loa vẫn kêu ở mức 50.
    ```js
    const amLuong = 0;
    console.log(amLuong || 50);
    ```
    Lỗi ở đâu? Sửa thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. `==` so sánh lỏng (ép kiểu), `===` so sánh chặt (cùng giá trị cùng kiểu).
   `0 == ''` là `true` nhưng `0 === ''` là `false`. Nên dùng `===` để tránh bẫy
   ép kiểu. Đáp án sai thường gặp: cho hai toán tử giống nhau.
2. `true`. `==` ép kiểu: `Number('')` là `0`, nên `0 == ''` trở thành
   `0 == 0`, kết quả `true`. Không phải vì cả hai đều falsy: `null == 0` lại là
   `false`.
   Đáp án sai thường gặp: `false`.
3. `false`. `===` yêu cầu cùng kiểu, chuỗi `'5'` khác số `5`. So như hai số:
   `Number('5') === 5`. Đáp án sai thường gặp: đổi sang `==`.
4. `Number.isNaN(x)`. `NaN` không bằng giá trị nào, kể cả chính nó, nên
   `x === NaN` luôn là `false`.
5. `false`, `true`, `false`.
6. `0 || 10` → `10` (vì `0` falsy); `0 ?? 10` → `0` (vì `0` không phải
   `null`/`undefined`). Khác nhau: `||` thay mọi giá trị falsy, `??` chỉ thay
   `null`/`undefined`. Đáp án sai thường gặp: nghĩ cả hai đều `10` hoặc đều `0`.
7. `'0'`, `' '` và `-1`. Đáp án sai thường gặp: coi `'0'` là falsy (nó là chuỗi
   không rỗng) hoặc coi số âm là falsy.
8. In ba dòng:
   ```text
   true
   false
   false
   ```
   (`5 >= 5` là `true`; `null === undefined` là `false`; `0 == undefined` là
   `false` vì với `==`, `undefined` chỉ bằng `null` và chính nó.) Đáp án sai:
   nghĩ `0 == undefined` là `true`.
9. In hai dòng:
   ```text
   x

   ```
   (`'' || 'x'` là `'x'` vì chuỗi rỗng falsy; `'' ?? 'x'` là chuỗi rỗng vì
   chuỗi rỗng không phải `null`/`undefined`.) Đáp án sai: nghĩ dòng hai là
   `'x'`.
10. `0` là falsy nên `||` lấy `50`, bỏ mất lựa chọn thật của khách. Sửa:
    `amLuong ?? 50`, in `0`.

</details>
