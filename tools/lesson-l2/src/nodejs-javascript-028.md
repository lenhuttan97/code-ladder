title: Callback: "xong thì gọi tôi"
+ https://developer.mozilla.org/en-US/docs/Glossary/Callback_function
+ https://nodejs.org/docs/latest-v22.x/api/errors.html#error-first-callbacks

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao kết quả của việc bất đồng bộ không thể `return` như bình thường.
2. Viết và gọi hàm theo quy ước callback nhận lỗi trước: `(error, result)`.
3. Dự đoán thứ tự in của code có `setTimeout`.
4. Nhận ra "callback hell" và nêu ba vấn đề của nó.

# Giải thích

Bài 013 truyền hàm cho `map` và `filter`. Hàm truyền vào để người khác gọi là **callback**. `map` gọi nó ngay lập tức. Bài này nói về callback được gọi **sau**.

## Vì sao phải "sau"?

JavaScript chạy code của bạn trên **một** luồng. Đọc file hay gọi mạng mất từ vài mili giây tới vài giây. Đứng chờ thì mọi thứ khác đứng theo. Nên những việc đó chạy kiểu: bắt đầu việc, **đi tiếp ngay**, và khi có kết quả thì gọi callback.

Giống như gọi món ở quán có thẻ rung: bạn nhận thẻ rồi về bàn. Món xong thì thẻ rung. Bạn không đứng ở quầy chờ, và người thu ngân không thể đưa món cho bạn ngay lúc đặt.

Hệ quả: hàm bất đồng bộ **không thể `return` kết quả**, vì lúc `return` thì kết quả chưa có.

## Quy ước lỗi trước

Lỗi cũng đến sau, nên `throw` không tới được nơi gọi. Node.js dùng quy ước: callback nhận `(error, result)`.

- Thành công: `callback(null, result)`.
- Thất bại: `callback(new Error(...))`.
- Nơi nhận luôn kiểm tra `error` trước.
- Gọi callback **đúng một lần**.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự chạy

`setTimeout(fn, ms)` gọi `fn` sau ít nhất `ms` mili giây. Ở đây nó đóng vai một lời gọi mạng:

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

- Dòng `2` in trước dòng `3`: `fetchUser` trở về ngay, callback chạy sau.
- Có `return` sau khi báo lỗi, để callback không bị gọi lần nữa.
- Lời gọi thứ hai cần kết quả của lời gọi thứ nhất, nên phải nằm **bên trong** callback.

### Callback hell

Ba bước phụ thuộc nhau, có kiểm tra lỗi đầy đủ:

@@code pyramid.mjs

Kết quả của `pyramid.mjs`:

@@out pyramid.mjs

Ba vấn đề:

1. Code trôi dần sang phải, và thứ tự các bước khó thấy.
2. Kiểm tra lỗi phải lặp lại ở mỗi tầng; quên một chỗ là lỗi biến mất.
3. Khó làm những việc như "chạy ba việc cùng lúc rồi gom kết quả".

Bài 029 và 030 giải quyết cả ba. Bạn vẫn cần hiểu callback, vì timer, sự kiện và nhiều API cũ của Node.js dùng nó.

## Cùng làm (We Do): chia sau

```js
function divideLater(a, b, callback) {
  setTimeout(() => {
    if (b === 0) {
      callback(____);
      ____;
    }
    callback(____, ____);
  }, 5);
}
```

Gợi ý: thiếu chỗ trống thứ hai thì khi chia cho 0, callback chạy mấy lần?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `repeat(times, delay, onTick, onDone)`: gọi `onTick(1)`, `onTick(2)`, ... rồi `onDone()`. Dùng `setInterval` và `clearInterval`.
2. `runAll(tasks, callback)`: chạy mọi tác vụ **cùng lúc**, trả kết quả theo thứ tự ban đầu; một cái lỗi thì báo lỗi đúng một lần. Bài này khó hơn vẻ ngoài.

@@code you_do.mjs

Để ý `runAll` phải tự đếm, tự nhớ đã lỗi chưa, tự xử lý danh sách rỗng. `Promise.all` ở bài sau làm hết những việc này.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **`return` kết quả của việc bất đồng bộ.** `price` được gán **sau khi** hàm đã trở về, nên nhận `undefined`. Phải dùng kết quả bên trong callback.
2. **Quên `return` sau khi báo lỗi.** Callback chạy hai lần: một lần báo lỗi, một lần báo thành công.
3. **Gọi hàm thay vì đưa hàm.** `sayHi()` chạy ngay và đưa chuỗi `'hi'` cho `setTimeout`. Viết `setTimeout(sayHi, 0)`.

# Tóm tắt

- Callback bất đồng bộ được gọi sau khi code hiện tại chạy xong.
- Kết quả chỉ dùng được bên trong callback, không `return` ra được.
- Quy ước Node.js: `(error, result)`, gọi đúng một lần.
- Nhiều bước nối nhau bằng callback thì lồng sâu và dễ sót lỗi.

Bài tiếp theo: `029-promises`, một object đại diện cho kết quả sẽ có.
=====QUIZ
# Quiz: Callback

Trả lời mà không mở lại bài.

1. Đoán thứ tự in:

   ```js
   console.log('A');
   setTimeout(() => console.log('B'), 0);
   console.log('C');
   ```

2. Vì sao hàm gọi mạng không thể `return` dữ liệu theo cách thường?
3. Viết callback xử lý kết quả của `readFile(path, callback)`: có lỗi thì in lỗi, không thì in nội dung.
4. Hàm báo cả lỗi lẫn thành công cho một yêu cầu. Nguyên nhân thường gặp?
5. Khác nhau giữa `setTimeout(save, 100)` và `setTimeout(save(), 100)`?
6. Nêu ba vấn đề của callback lồng nhau.
7. Vì sao `try { fetchUser(1, cb) } catch {}` không bắt được lỗi mạng?
8. Đoạn sau in gì, vì sao?

   ```js
   let user;
   fetchUser(1, (error, result) => { user = result; });
   console.log(user);
   ```

<details><summary>Đáp án gợi ý</summary>

1. `A C B`: callback chỉ chạy khi code hiện tại đã xong, dù chờ 0 ms.
2. Hàm trở về trước khi có dữ liệu.
3. `(error, data) => { if (error) { console.error(error); return; } console.log(data); }`
4. Thiếu `return` sau `callback(error)`.
5. Cái đầu đưa hàm để chạy sau; cái sau chạy `save` ngay và đưa kết quả của nó.
6. Lồng sâu khó đọc; kiểm tra lỗi lặp lại ở mỗi tầng; khó chạy song song rồi gom kết quả.
7. Lỗi xảy ra sau khi khối `try` đã xong; nó được đưa vào tham số `error`.
8. `undefined`: dòng in chạy trước callback.

</details>
