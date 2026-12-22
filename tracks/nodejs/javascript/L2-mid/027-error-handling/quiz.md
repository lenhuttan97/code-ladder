# Quiz: Xử lý lỗi

Trả lời mà không mở lại bài.

1. Đoán thứ tự in:

   ```js
   try {
     console.log(1);
     throw new Error('x');
     console.log(2);
   } catch {
     console.log(3);
   } finally {
     console.log(4);
   }
   ```

2. Phân loại: (a) người dùng nhập email thiếu `@`; (b) `Cannot read properties of undefined`; (c) file cấu hình chưa có. Cái nào nên `catch`, cái nào phải sửa code?
3. Viết class `OutOfStockError` có thêm thuộc tính `product`.
4. Vì sao kiểm tra `instanceof` tốt hơn so chuỗi `error.message`?
5. Đoạn này có vấn đề gì?

   ```js
   try { await save(order); } catch (e) { console.log(e); }
   showMessage('Đã lưu');
   ```

6. `throw 'sai rồi'` thiếu gì so với `throw new Error('sai rồi')`?
7. Bạn bắt lỗi mạng và muốn báo "không tải được đơn 15", vẫn giữ lỗi gốc. Viết dòng `throw`.
8. Hàm sau trả về gì? `() => { try { throw new Error(); } finally { return 1; } }`

<details><summary>Đáp án gợi ý</summary>

1. `1 3 4`.
2. (a) và (c) lường trước được, nên bắt và xử lý. (b) là bug, phải sửa code.
3. `class OutOfStockError extends Error { constructor(product) { super(`${product} is out of stock`); this.name = 'OutOfStockError'; this.product = product; } }`
4. Thông điệp có thể đổi chữ hoặc được dịch; class thì không.
5. Lưu thất bại vẫn hiện "Đã lưu". Đưa `showMessage` vào trong `try`, sau `save`.
6. Không có `message`, `name`, `stack`.
7. `throw new Error('cannot load order 15', { cause: error });`
8. `1`, và lỗi bị nuốt. Không `return` trong `finally`.

</details>
