title: Xử lý lỗi: ném đúng chỗ, bắt đúng loại
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán thứ tự chạy của `try`, `catch`, `finally`.
2. Ném lỗi bằng `throw new Error(...)` khi hàm không làm được việc của nó.
3. Tạo class lỗi riêng và chỉ bắt đúng loại lỗi mình xử lý được.
4. Bọc lỗi cấp thấp bằng thông điệp có ngữ cảnh mà không làm mất nguyên nhân.

# Giải thích

Bài 018 dùng `try/catch` khi `JSON.parse` gặp chuỗi sai. Bài 025 ném lỗi khi rút quá số dư. Giờ ta xem cơ chế đầy đủ.

Khi `throw` chạy, JavaScript **dừng** hàm hiện tại và đi ngược lên từng nơi gọi, tới khi gặp một `catch`. Không gặp cái nào thì chương trình dừng và in stack trace.

```text
try      chạy; có lỗi thì nhảy sang catch ngay, bỏ các dòng còn lại
catch    chỉ chạy khi có lỗi
finally  luôn chạy, dù ổn, có lỗi, hay có return
```

## Hai loại lỗi

- **Lỗi đã lường trước**: người dùng nhập sai, file không có, hết hàng. Chương trình biết phải làm gì tiếp.
- **Lỗi lập trình (bug)**: đọc thuộc tính của `undefined`, gõ sai tên hàm. Phải sửa code, không phải `catch`.

Bắt chung hai loại rồi báo "dữ liệu không hợp lệ" sẽ giấu bug rất lâu. Class lỗi riêng giúp phân biệt.

## Bắt ở đâu?

Bắt ở nơi **quyết định được bước tiếp theo**. Hàm đọc file không biết nên hỏi lại người dùng hay dùng giá trị mặc định; nơi gọi nó mới biết. Không biết làm gì thì để lỗi đi tiếp.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự chạy

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

Lần sau, `parsed` không được in: lỗi ở dòng `JSON.parse` làm bỏ qua phần còn lại của `try`. `finished reading` in cả hai lần, dù `return` đã chạy trước đó.

### Class lỗi riêng

@@code custom_error.mjs

Kết quả của `custom_error.mjs`:

@@out custom_error.mjs

- `field` cho nơi gọi biết hiển thị lỗi cạnh ô nào, khỏi phải phân tích chuỗi thông điệp.
- `instanceof` phân loại. Lần thứ ba, `register(undefined)` là bug của người gọi, và nó không bị báo nhầm thành lỗi nhập liệu.

### Giữ nguyên nhân

@@code cause.mjs

Kết quả của `cause.mjs`:

@@out cause.mjs

Thông điệp mới nói **đang làm gì** thì hỏng; `cause` giữ chi tiết kỹ thuật. Khi không ai bắt, Node.js in cả hai.

## Cùng làm (We Do): tên mặc định

`findUser` ném `NotFoundError` khi không thấy. `userName` trả về `'Khách'` trong trường hợp đó, nhưng **chỉ** trong trường hợp đó:

```js
function userName(users, id) {
  try {
    return findUser(users, id).name;
  } catch (error) {
    if (____) {
      return 'Khách';
    }
    ____;
  }
}
```

Gợi ý: nếu `users` là `undefined` thì `findUser` cũng lỗi. Trả về `'Khách'` lúc đó có đúng không?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `node --test you_do.test.mjs` (bài 033 dạy cách viết test này).

1. `parseAge(text)`: trả về số nguyên không âm, còn lại ném `RangeError`. Cẩn thận: `Number('')` bằng 0.
2. `tryAll(actions)`: chạy lần lượt tới khi có cái thành công. Tất cả đều lỗi thì ném `AggregateError` chứa mọi lỗi.
3. `withResource(open, use)`: mở, dùng, và **luôn** đóng.

@@code you_do.mjs

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **`catch` rỗng.** Hàm báo `saved` dù chưa lưu gì. Nếu thật sự muốn bỏ qua, chỉ bỏ qua đúng một loại lỗi và ghi rõ lý do.
2. **Ném chuỗi.** Không có `message`, không có `stack`, không biết lỗi từ đâu. Luôn ném `new Error(...)`.
3. **`return` trong `finally`.** Nó ghi đè kết quả, và nuốt cả lỗi. `finally` chỉ để dọn dẹp.
4. **Mong `try` bắt được lỗi trong callback chạy sau.** Khi callback chạy, khối `try` đã xong từ lâu. Bài 028 tới 030 xử lý chuyện này.

# Tóm tắt

- `throw` dừng hàm và đi ngược lên tới `catch` gần nhất.
- `finally` luôn chạy, dùng để dọn dẹp.
- Class lỗi riêng mang thêm dữ liệu, và giúp phân biệt lỗi lường trước với bug.
- Không xử lý được thì ném tiếp; thêm ngữ cảnh bằng `cause`.

Bài tiếp theo: `028-callbacks`, khi kết quả đến sau.
=====QUIZ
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
