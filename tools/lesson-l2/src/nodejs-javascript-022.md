title: this: ai đang gọi hàm này?
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/bind

# Mục tiêu

Sau bài này, người học làm được:

1. Đoán đúng giá trị của `this` bằng cách nhìn **chỗ gọi** hàm.
2. Đặt `this` theo ý muốn bằng `call`, `apply`, `bind`.
3. Dùng hàm mũi tên để giữ `this` của hàm bao ngoài.
4. Sửa lỗi mất `this` khi truyền phương thức làm callback.

# Giải thích

Bài 021: hàm nhớ **biến** theo nơi nó được viết ra. `this` thì ngược lại: với hàm thường, `this` được quyết định **mỗi lần gọi**, tùy vào cách gọi.

`this` giống chữ "tôi" trong một tờ giấy giới thiệu. Ai cầm giấy lên đọc thì "tôi" là người đó, không phải người viết ra tờ giấy.

## Bốn cách gọi

Nhìn vào chỗ gọi và hỏi lần lượt:

| Cách gọi | `this` là |
|---|---|
| `obj.method()` | `obj`, thứ đứng trước dấu chấm |
| `fn.call(x)`, `fn.apply(x)`, hàm từ `fn.bind(x)` | `x` |
| `new Fn()` | đối tượng mới (bài 024) |
| `fn()` | `undefined` trong strict mode; ngược lại là đối tượng toàn cục |

Module và thân `class` luôn ở **strict mode**. File thường thì thêm `'use strict'` ở dòng đầu.

## Hàm mũi tên không có `this` riêng

Trong hàm mũi tên, `this` được tìm như một biến thường: lấy từ hàm bao ngoài. Cách gọi không thay đổi được nó.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một hàm, hai người gọi

@@code demo.js

Kết quả của `demo.js`:

@@out demo.js

`minh.greet` và `lan.greet` là **cùng một hàm**. Thứ đứng trước dấu chấm quyết định `this`.

### Tự chọn `this`

@@code call_apply_bind.js

Kết quả của `call_apply_bind.js`:

@@out call_apply_bind.js

- `call` gọi ngay, tham số viết lần lượt. `apply` gọi ngay, tham số nằm trong một mảng.
- `bind` **không** gọi; nó trả về hàm mới đã gắn sẵn `this`, và có thể gắn luôn vài tham số đầu.

### Mũi tên bên trong phương thức

@@code arrow.js

Kết quả của `arrow.js`:

@@out arrow.js

Hàm truyền cho `map` là hàm mũi tên, nên `this` của nó là `this` của `list`, tức `team`.

## Cùng làm (We Do): cộng vào giỏ hàng

Dòng này báo `Cannot read properties of undefined`:

```js
[100, 200].forEach(cart.add);
```

1. `forEach` gọi hàm nhận được theo cách nào trong bảng: `obj.method()` hay `fn()`?
2. Sửa bằng hàm mũi tên: `[100, 200].forEach((price) => ____);`
3. Sửa bằng `bind`: `[100, 200].forEach(cart.add.bind(____));`

Gợi ý: `cart.add` không có ngoặc tròn chỉ **lấy** hàm ra. Dấu chấm lúc đó không còn tác dụng.

Đáp án (`we_do.js`):

@@code we_do.js

@@out we_do.js

Cách dùng hàm mũi tên thường dễ đọc hơn, vì nhìn thấy rõ `cart.add(price)`.

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: đoán ba kết quả trước khi chạy:

   ```js
   const player = { score: 10, read() { return this.score; } };
   const other = { score: 99, read: player.read };
   console.log(player.read(), other.read(), player.read.call({ score: 7 }));
   ```

2. `you_do_2.js`: `stopwatch.start(run)` truyền một callback cho `run`, và callback phải tăng `stopwatch.ticks`. Viết callback bằng loại hàm nào?
3. `you_do_3.js`: tự viết `myBind(fn, thisValue, ...first)` bằng closure và `apply`.

Lời giải bài 3:

@@code you_do_3.js

@@out you_do_3.js

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

1. **Lấy phương thức ra khỏi object.** `const { greet } = user` rồi `greet()` là cách gọi `fn()`, nên `this` là `undefined`.
2. **Dùng `function` làm callback bên trong phương thức.** `map` gọi nó kiểu `fn()`. Đổi thành hàm mũi tên.
3. **Dùng hàm mũi tên làm phương thức.** `this` là của cả file (trong file thường là một object rỗng), không phải `user`; `call(user)` cũng không đổi được. Viết `greet() { ... }`.
4. **Tưởng `bind` là gọi.** Nó trả về một hàm. Muốn gọi ngay thì dùng `call`.

# Tóm tắt

- Hàm thường: `this` phụ thuộc cách gọi. Nhìn thứ đứng trước dấu chấm.
- `call`, `apply` gọi ngay với `this` cho trước; `bind` trả về hàm đã gắn `this`.
- Hàm mũi tên lấy `this` từ hàm bao ngoài.
- Phương thức viết bằng `method() {}`; callback bên trong viết bằng hàm mũi tên.

Bài tiếp theo: `023-prototypes`, vì sao object gọi được cả những phương thức nó không tự có.
=====QUIZ
# Quiz: this

Trả lời mà không mở lại bài.

1. Muốn biết `this` của một hàm thường là gì, nhìn vào đâu?
2. Đoán kết quả của hai dòng cuối (strict mode):

   ```js
   const car = { brand: 'VF', show() { return this.brand; } };
   const bike = { brand: 'Giant', show: car.show };
   console.log(bike.show());
   const f = car.show;
   f();
   ```

3. `call`, `apply` và `bind` khác nhau thế nào?
4. Vì sao `button.onClick(user.save)` làm mất `this`? Nêu hai cách sửa.
5. Trong phương thức, `items.map(function (x) { return this.rate * x; })` báo lỗi. Sửa bằng cách ngắn nhất.
6. Object sau in gì khi gọi `timer.show()`? Vì sao?

   ```js
   const timer = { seconds: 5, show: () => console.log(this.seconds) };
   ```

7. Hàm trả về từ `fn.bind(a)` được gọi bằng `.call(b)`. `this` là `a` hay `b`?
8. Dùng `apply` để gọi `Math.max` với `[3, 9, 4]`. Ngày nay viết gọn hơn thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Chỗ gọi, không phải chỗ viết hàm.
2. `Giant`; dòng cuối ném `TypeError` vì `this` là `undefined`.
3. `call` và `apply` gọi ngay (tham số rời, tham số trong mảng). `bind` trả về hàm mới.
4. Chỉ truyền hàm, không kèm object. `() => user.save()` hoặc `user.save.bind(user)`.
5. Đổi sang hàm mũi tên: `items.map((x) => this.rate * x)`.
6. `undefined`: hàm mũi tên lấy `this` của file, không phải `timer`.
7. `a`.
8. `Math.max.apply(null, [3, 9, 4])`; viết `Math.max(...[3, 9, 4])`.

</details>
