title: async/await: viết code chờ như code thường
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lại chuỗi `.then` bằng `async` và `await`, bắt lỗi bằng `try/catch`.
2. Giải thích `await` dừng cái gì và không dừng cái gì.
3. Chạy các việc độc lập cùng lúc thay vì lần lượt.
4. Tránh bốn lỗi `await` hay gặp trong `if`, `forEach`, `filter` và `return`.

# Giải thích

Chuỗi `.then` ở bài 029 đã phẳng, nhưng vẫn khác code thường: muốn dùng `user` ở bước ba phải truyền nó qua bước hai, và `if` hay vòng lặp thì khó viết. `async/await` là cú pháp viết trên nền Promise để giải quyết việc đó.

- `async` trước hàm: hàm **luôn trả về Promise**. `return x` thành Promise có giá trị `x`; `throw` thành Promise thất bại.
- `await promise`: tạm dừng **hàm này** tới khi có kết quả, rồi lấy giá trị ra. Promise thất bại thì `await` **ném lỗi**, nên `try/catch` bắt được.

## `await` không dừng chương trình

Nó chỉ dừng hàm chứa nó. Nơi gọi vẫn chạy tiếp ngay, và mọi việc khác cũng vậy. `await` chỉ dùng được trong hàm `async`, hoặc ở ngoài cùng của module.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đọc từ trên xuống

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

- `user` vẫn dùng được ở dòng `return`, không phải truyền qua từng bước.
- Một `try/catch` bắt lỗi của cả hai bước.
- Quên `await` thì nhận Promise, chưa phải kết quả.

### Ai chạy trước?

@@code order.mjs

Kết quả của `order.mjs`:

@@out order.mjs

Hàm `async` chạy ngay như hàm thường cho tới `await` **đầu tiên**. Tới đó nó nhường, và nơi gọi đi tiếp.

### Lần lượt hay cùng lúc?

@@code parallel.mjs

Kết quả của `parallel.mjs`:

@@out parallel.mjs

`await` từng dòng nghĩa là việc sau chỉ bắt đầu khi việc trước xong. Nếu chúng không cần kết quả của nhau, hãy bắt đầu tất cả rồi chờ một lần bằng `Promise.all`.

## Cùng làm (We Do): giá sau giảm

Giá và mức giảm đến từ hai nơi độc lập:

```js
____ function finalPrice(product) {
  const [price, discount] = await ____([getPrice(product), getDiscount()]);
  if (price === undefined) {
    ____ new Error(`unknown product ${product}`);
  }
  return ____;
}
```

Gợi ý: `getDiscount` có cần biết giá không? Trong hàm `async`, làm gì để Promise trả về thành thất bại?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `retry(task, { times, delay })`: thử lại khi lỗi, chờ lâu gấp đôi mỗi lần, và ném lỗi cuối cùng nếu hết lượt.
2. `mapInOrder(items, fn)`: chạy **từng cái một**, đúng thứ tự.
3. `mapWithLimit(items, limit, fn)`: chạy tối đa `limit` việc cùng lúc, kết quả giữ thứ tự ban đầu. Gợi ý: cho `limit` "công nhân" cùng lấy việc từ một danh sách.

@@code you_do.mjs

Bài 3: các công nhân dùng chung biến `next`. Không sợ hai công nhân lấy trùng việc, vì giữa `const index = next` và `next += 1` không có `await`, nên không ai chen vào được.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Quên `await` trong `if`.** Promise là một object, và object luôn truthy. Lỗi này từng gây ra lỗ hổng phân quyền thật.
2. **`forEach` với hàm `async`.** `forEach` không chờ ai. Dùng `for...of` để chạy lần lượt, hoặc `Promise.all(items.map(...))` để chạy cùng lúc.
3. **`return promise` trong `try`.** Lỗi xảy ra sau khi hàm đã ra khỏi `try`, nên `catch` không thấy. Bên trong `try` phải viết `return await`.
4. **`filter` với hàm `async`.** Mỗi lần gọi trả về Promise, luôn truthy, nên giữ lại tất cả. Tính xong mọi điều kiện bằng `Promise.all` trước, rồi mới lọc.

# Tóm tắt

- Hàm `async` luôn trả về Promise; `await` lấy giá trị ra hoặc ném lỗi.
- `await` chỉ tạm dừng hàm chứa nó.
- Việc độc lập thì dùng `Promise.all`; việc phụ thuộc nhau thì `await` lần lượt.
- Không dùng hàm `async` với `forEach` và `filter`.

Bài tiếp theo: `031-event-loop-basics`, ai quyết định việc nào chạy trước.
=====QUIZ
# Quiz: async/await

Trả lời mà không mở lại bài.

1. Hàm `async` có `return 5` trả về gì cho nơi gọi?
2. Viết lại bằng `async/await`: `getUser(1).then((u) => getOrders(u)).then(show).catch(report)`.
3. Đoán thứ tự in:

   ```js
   async function f() {
     console.log('A');
     await null;
     console.log('B');
   }
   f();
   console.log('C');
   ```

4. Ba lời gọi độc lập, mỗi cái 1 giây. Đoạn sau mất bao lâu? Sửa để còn khoảng 1 giây.

   ```js
   const a = await load('a');
   const b = await load('b');
   const c = await load('c');
   ```

5. `if (hasPermission(user)) { ... }` với `hasPermission` là hàm `async`. Nguy hiểm ở đâu?
6. Vì sao `orders.forEach(async (o) => { await save(o); }); console.log('đã lưu hết');` in sai sự thật? Viết lại.
7. Trong `try`, vì sao `return await save()` khác `return save()`?
8. Có 1000 ảnh cần tải lên. Vì sao `Promise.all(images.map(upload))` có thể gây rắc rối? Nên làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Promise thành công với giá trị 5.
2. `try { const u = await getUser(1); show(await getOrders(u)); } catch (e) { report(e); }`
3. `A C B`.
4. 3 giây. `const [a, b, c] = await Promise.all([load('a'), load('b'), load('c')]);`
5. Promise luôn truthy nên ai cũng được phép. Thêm `await`.
6. `forEach` không chờ. `for (const o of orders) await save(o);` hoặc `await Promise.all(orders.map(save))`.
7. Không có `await` thì lỗi xảy ra sau khi rời `try`, `catch` không bắt được.
8. 1000 kết nối cùng lúc làm quá tải máy bạn hoặc máy chủ. Giới hạn số việc đồng thời.

</details>
