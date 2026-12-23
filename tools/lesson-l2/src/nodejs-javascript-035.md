title: Iterator và generator: tự tạo thứ lặp được
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Iteration_protocols
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích `for...of` hỏi một đối tượng điều gì để lặp qua nó.
2. Làm cho class của mình lặp được bằng `Symbol.iterator`.
3. Viết cùng thứ đó ngắn hơn bằng generator `function*` và `yield`.
4. Dùng generator cho dãy vô hạn và dữ liệu tải từng phần.

# Giải thích

Bài 034 dùng `for...of` trên `Map` và `Set`. Nó cũng chạy trên mảng và chuỗi, nhưng không chạy trên object thường. Điều gì làm nên khác biệt?

Đó là một thỏa thuận gồm hai phần:

- **Iterable** (lặp được): có phương thức tên `Symbol.iterator`, trả về một iterator.
- **Iterator**: có phương thức `next()`, trả về `{ value, done }`.

`for...of`, `[...x]`, destructuring và `Promise.all` đều chỉ dựa vào thỏa thuận này. Đối tượng nào tuân theo thì dùng được với tất cả.

`Symbol.iterator` là một khóa đặc biệt, bảo đảm không trùng với bất kỳ tên thuộc tính nào bạn đặt.

## Generator

`function*` tạo ra iterator mà không phải tự viết `next()`. Gọi nó **chưa chạy** thân hàm. Mỗi lần `next()`, thân hàm chạy tới `yield` kế tiếp, đưa giá trị ra rồi **đứng yên** ở đó, giữ nguyên mọi biến.

# Ví dụ

## Ví dụ mẫu (I Do)

### Làm bằng tay điều `for...of` làm

@@code protocol.mjs

Kết quả của `protocol.mjs`:

@@out protocol.mjs

### Class lặp được

@@code range.mjs

Kết quả của `range.mjs`:

@@out range.mjs

- Tên phương thức viết trong ngoặc vuông vì nó là một giá trị (`Symbol`), không phải chữ.
- `current` nằm trong closure (bài 021) và được tạo mới mỗi lần lặp, nên lặp nhiều lần được.
- Chỉ viết một phương thức mà có luôn `for...of`, spread, `Math.max(...)` và destructuring.

### Cùng việc đó bằng generator

@@code generator.mjs

Kết quả của `generator.mjs`:

@@out generator.mjs

Mười dòng trong `Range` còn ba. Phần sau cho thấy thân hàm chạy từng đoạn: `start` chỉ in khi có `next()` đầu tiên, sau `created`.

### Dãy vô hạn

@@code infinite.mjs

Kết quả của `infinite.mjs`:

@@out infinite.mjs

`for (;;)` không treo máy, vì mỗi số chỉ được tạo ra khi có người hỏi. `filter`, `map`, `take` trên iterator có từ Node.js 22; chúng làm việc với từng phần tử và dừng sau khi đủ 3 số.

## Cùng làm (We Do): chia lô

```js
function* batches(items, size) {
  let batch = [];
  for (const item of items) {
    batch.push(item);
    if (____) {
      ____ batch;
      batch = ____;
    }
  }
  if (____) {
    yield batch;
  }
}
```

Gợi ý: 5 phần tử với lô 2 thì phần tử cuối được trả ra ở đâu? Danh sách rỗng thì trả ra mấy lô?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `zip(first, second)`: ghép từng cặp, dừng ở bên ngắn hơn.
2. `walk(node)`: đi qua cây thư mục, trả ra tên từng mục. Gợi ý: `yield*` trả ra mọi phần tử của một iterable khác.
3. `pages(loadPage)`: API trả về từng trang; người dùng chỉ muốn lặp qua từng phần tử. Dùng `async function*` và `for await`.

@@code you_do.mjs

Ở bài 3, nơi gọi dừng lại sau 3 phần tử thì trang thứ ba không bao giờ được tải. Test kiểm tra đúng điều đó.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Dùng một generator hai lần.** Lần sau đã cạn. Gọi lại hàm để có cái mới, hoặc đổi sang mảng.
2. **`for...of` trên object thường.** Object không có `Symbol.iterator`. Dùng `Object.entries(obj)`.
3. **Dùng `return` để đưa ra phần tử cuối.** Giá trị `return` bị bỏ qua khi lặp. Dùng `yield`.
4. **Tìm `length` hay chỉ số trên generator.** Nó không biết trước có bao nhiêu phần tử.

# Tóm tắt

- Iterable có `Symbol.iterator`; iterator có `next()` trả về `{ value, done }`.
- `function*` và `yield` viết iterator như viết vòng lặp.
- Giá trị được tạo khi cần, nên dãy vô hạn và dữ liệu lớn đều ổn.
- `yield*` nối một iterable khác; `for await` cho nguồn bất đồng bộ.

Bài tiếp theo: `036-regex`, tìm và trích dữ liệu trong chuỗi theo mẫu.
=====QUIZ
# Quiz: Iterator và generator

Trả lời mà không mở lại bài.

1. `for...of` cần đối tượng có gì? Iterator cần có gì?
2. Vì sao mảng lặp được còn `{ a: 1 }` thì không? Muốn lặp object thì viết thế nào?
3. Đoán những gì được in:

   ```js
   function* g() { console.log('A'); yield 1; console.log('B'); }
   const it = g();
   console.log('C');
   it.next();
   ```

4. Viết generator `countdown(n)` cho ra `n, n-1, ..., 1`.
5. `const it = countdown(3); [...it]; [...it];` lần hai cho gì?
6. Vì sao `while (true) { yield id++; }` không làm treo chương trình?
7. Thêm một phương thức để `for (const song of playlist)` chạy được, với bài hát nằm trong `this.songs`.
8. `yield` và `yield*` khác nhau thế nào khi áp dụng lên `[1, 2]`?

<details><summary>Đáp án gợi ý</summary>

1. Phương thức `Symbol.iterator` trả về iterator; iterator có `next()` trả về `{ value, done }`.
2. Mảng có sẵn `Symbol.iterator`. `for (const [key, value] of Object.entries(obj))`.
3. `C`, `A`. `B` chưa in, vì hàm dừng ở `yield`.
4. `function* countdown(n) { while (n > 0) { yield n; n -= 1; } }`
5. `[]`: generator đã cạn.
6. Hàm dừng ở mỗi `yield` cho tới khi có người gọi `next()`.
7. `*[Symbol.iterator]() { yield* this.songs; }`
8. `yield [1, 2]` cho một phần tử là cả mảng; `yield* [1, 2]` cho hai phần tử.

</details>
