# Quiz: JSON

1. Vì sao cần đổi object thành chuỗi? Nêu hai nơi dùng.
2. Chuỗi nào là JSON hợp lệ: `{"a": 1}`, `{a: 1}`, `[1, 2,]`, `"xin chào"`, `null`?
3. Điều gì xảy ra với thuộc tính `undefined`, hàm, `NaN`, `Date` khi `stringify`?
4. Tham số `null, 2` trong `JSON.stringify(x, null, 2)` để làm gì?
5. **Đoán output.** `console.log(JSON.stringify([undefined, 1]), JSON.stringify({ a: undefined }));`
6. **Đoán output.** `console.log(JSON.parse("[1,2]").length, JSON.parse('"5"') + 1);`
7. **Tìm lỗi.** `"[object Object]" is not valid JSON`. Bạn đã làm gì sai?
8. **Tìm lỗi.** Sau khi đọc lại từ JSON, `order.date.getFullYear()` báo không phải hàm. Vì sao?
9. JSON đọc thành công rồi, vì sao vẫn phải kiểm tra dữ liệu?
10. So `JSON.parse(JSON.stringify(x))` với `structuredClone(x)`: nêu một khác biệt.

<details>
<summary>Đáp án gợi ý</summary>

1. Ra khỏi bộ nhớ của chương trình: ghi file, gửi qua mạng, lưu trong trình duyệt.
2. `{"a": 1}`, `"xin chào"`, `null`.
3. Biến mất; biến mất; `null`; thành chuỗi.
4. Xuống dòng và thụt lề 2 dấu cách.
5. `[null,1] {}`. Trong mảng, `undefined` thành `null` để giữ vị trí.
6. `2 51`: `parse('"5"')` là chuỗi `"5"`.
7. Đưa object vào `parse`, hoặc ghép object vào chuỗi mà quên `stringify`.
8. `Date` đã thành chuỗi. Dùng `new Date(order.date)`.
9. JSON đúng cú pháp nhưng có thể thiếu trường, sai kiểu.
10. `structuredClone` giữ được `Date`; JSON thì đổi thành chuỗi và bỏ `undefined`.

</details>
