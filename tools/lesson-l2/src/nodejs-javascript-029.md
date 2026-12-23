title: Promise: lời hứa về một kết quả
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise

# Mục tiêu

Sau bài này, người học làm được:

1. Nêu ba trạng thái của Promise và quy tắc chuyển trạng thái.
2. Nối nhiều bước bằng `.then`, và bắt lỗi của cả chuỗi bằng một `.catch`.
3. Bọc một hàm dùng callback thành hàm trả về Promise.
4. Chọn đúng giữa `Promise.all`, `allSettled`, `any` và `race`.

# Giải thích

Bài 028 đưa callback **vào** hàm. Promise đảo lại: hàm trả **ra** một object đại diện cho kết quả sẽ có. Có object trong tay, bạn cất nó vào biến, truyền đi, gom nhiều cái lại.

Quay lại quán có thẻ rung: Promise chính là cái thẻ. Bạn cầm nó ngay lập tức, còn món thì đến sau.

## Ba trạng thái

```text
            ┌──> fulfilled (có giá trị)
pending ────┤
            └──> rejected  (có lỗi)
```

Promise chỉ đổi trạng thái **một lần**, rồi giữ nguyên mãi mãi. Vì vậy nó không mắc lỗi "gọi callback hai lần".

## `.then` tạo ra Promise mới

Đây là phần quan trọng nhất. `.then(fn)` trả về một Promise **mới**, và kết quả của nó phụ thuộc vào `fn`:

| `fn` làm gì | Promise mới |
|---|---|
| `return giá_trị` | thành công với giá trị đó |
| `return promise_khác` | **chờ** promise đó rồi lấy kết quả của nó |
| `throw lỗi` | thất bại với lỗi đó |

Khi một bước thất bại, mọi `.then` phía sau bị bỏ qua cho tới `.catch` gần nhất.

# Ví dụ

## Ví dụ mẫu (I Do)

### Tạo và nối

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

- `new Promise((resolve, reject) => ...)`: gọi `resolve` khi có kết quả, `reject` khi có lỗi.
- In ngay thì thấy `<pending>`: có thẻ, chưa có món.
- `fetchUser(-1)` thất bại, nên `skipped` không được in, và `.catch` nhận lỗi.

### Kim tự tháp biến mất

Ba bước của `pyramid.mjs` ở bài 028, viết lại:

@@code flat_chain.mjs

Kết quả của `flat_chain.mjs`:

@@out flat_chain.mjs

Các bước nằm thẳng hàng theo đúng thứ tự, và một `.catch` lo lỗi của **mọi** bước.

### Gom nhiều Promise

@@code combine.mjs

Kết quả của `combine.mjs`:

@@out combine.mjs

| Hàm | Dùng khi |
|---|---|
| `all` | cần **tất cả**; một cái lỗi là lỗi luôn |
| `allSettled` | muốn biết kết quả của từng cái, kể cả lỗi |
| `any` | cần **một** cái thành công, như thử nhiều máy chủ |
| `race` | lấy cái xong trước, dù thành công hay lỗi |

File `.mjs` cho phép dùng `await` để chờ Promise ngay ở ngoài cùng; bài 030 giải thích kỹ.

## Cùng làm (We Do): đổi callback thành Promise

```js
function divideLater(a, b) {
  return new Promise((____, ____) => {
    setTimeout(() => {
      if (b === 0) {
        ____(new Error('cannot divide by zero'));
        return;
      }
      ____(a / b);
    }, 5);
  });
}

divideLater(100, 5)
  .then((result) => ____ divideLater(result, 2))
  .then((result) => console.log(result));
```

Gợi ý: hàm mũi tên có ngoặc nhọn và không có ngoặc nhọn khác nhau ở chỗ nào? Dòng `.then` này có cần chữ `return` không?

Đáp án (`we_do.mjs`): `resolve, reject`; `reject`; `resolve`. Chỗ trống cuối để **trống**, vì hàm mũi tên không có `{ }` tự trả về.

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `delay(ms, value)`: Promise thành công với `value` sau `ms` mili giây.
2. `withTimeout(promise, ms)`: thất bại nếu `promise` chưa xong sau `ms`. Gợi ý: `race`. Nhớ hủy timer khi không cần nữa.
3. `promisify(fn)`: biến hàm dùng callback `(error, result)` thành hàm trả về Promise.

@@code you_do.mjs

Node.js có sẵn `promisify` trong `node:util`, và phần lớn module có bản dùng Promise, như `node:fs/promises`.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Quên `return` trong `.then` có `{ }`.** Bước sau nhận `undefined` và không chờ. Đây là lỗi hay gặp nhất với Promise.
2. **`.catch` giữa chuỗi rồi đi tiếp.** Sau `.catch`, chuỗi coi như đã ổn. Muốn dừng thì `throw` lại trong `.catch`.
3. **Tưởng Promise chạy khi `.then`.** Hàm truyền vào `new Promise` chạy **ngay** và một lần. Muốn chạy lại, như khi thử lại, thì phải gọi lại hàm tạo ra Promise.
4. **Không ai bắt lỗi.** Mặc định Node.js in lỗi và **dừng** chương trình khi có `unhandledRejection`. Mỗi chuỗi phải kết thúc bằng `.catch`, hoặc được trả về cho nơi gọi.

# Tóm tắt

- Promise có ba trạng thái và chỉ đổi một lần.
- `.then` trả về Promise mới; nhớ `return` để bước sau chờ được.
- Một `.catch` cuối chuỗi bắt lỗi của mọi bước trước.
- `all` cần tất cả, `allSettled` xem từng cái, `any` cần một, `race` lấy cái nhanh nhất.

Bài tiếp theo: `030-async-await`, viết chuỗi Promise như code bình thường.
=====QUIZ
# Quiz: Promise

Trả lời mà không mở lại bài.

1. Kể ba trạng thái. Promise đã `fulfilled` có thể thành `rejected` không?
2. `.then(fn)` trả về gì? Kết quả ra sao khi `fn` trả về một Promise khác?
3. Đoán kết quả:

   ```js
   Promise.resolve(1)
     .then((n) => n + 1)
     .then((n) => { n * 10; })
     .then((n) => console.log(n));
   ```

4. Đoán những gì được in:

   ```js
   Promise.reject(new Error('x'))
     .then(() => console.log('A'))
     .catch(() => console.log('B'))
     .then(() => console.log('C'));
   ```

5. Trang chủ tải 5 khối độc lập; một khối lỗi vẫn hiện các khối còn lại. Dùng hàm gom nào?
6. Đặt hàng cần cả tồn kho lẫn giá. Dùng hàm gom nào?
7. Viết hàm `wait(ms)` trả về Promise.
8. Bạn lưu `const p = fetchUser(1)` rồi `.then` nó ba lần. Yêu cầu mạng được gửi mấy lần?

<details><summary>Đáp án gợi ý</summary>

1. `pending`, `fulfilled`, `rejected`. Không, chỉ đổi một lần.
2. Một Promise mới. Nó chờ Promise kia và lấy kết quả của nó.
3. `undefined`: hàm có `{ }` mà không `return`. Sai hay gặp: `20`.
4. `B`, `C`.
5. `Promise.allSettled`.
6. `Promise.all`.
7. `const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));`
8. Một lần: yêu cầu được gửi khi gọi `fetchUser`.

</details>
