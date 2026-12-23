title: Vòng lặp sự kiện: việc nào chạy trước?
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model
+ https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán thứ tự in của code có `setTimeout`, Promise và `await`.
2. Phân biệt microtask với macrotask.
3. Giải thích vì sao `setTimeout(fn, 0)` không chạy ngay.
4. Nhận ra code làm nghẽn vòng lặp sự kiện, và chia nhỏ nó.

# Giải thích

Bài 028 tới 030 nói callback chạy "sau". Bài này trả lời: sau cái gì, và ai trước ai.

JavaScript có một **call stack**: hàm đang chạy nằm trên cùng, xong thì được lấy ra. Khi stack còn hàm, **không** gì khác chen vào được. Callback phải xếp hàng, và có hai hàng:

- **Macrotask**: `setTimeout`, `setInterval`, sự kiện mạng, đọc file.
- **Microtask**: `.then`, phần sau `await`, `queueMicrotask`.

**Vòng lặp sự kiện** (event loop) lặp mãi:

```text
1. chạy hết code đang có trong stack
2. chạy HẾT hàng microtask, kể cả những cái mới được thêm trong lúc chạy
3. lấy MỘT macrotask ra chạy, rồi quay lại bước 2
```

Quán cà phê có một nhân viên. Khách ở quầy phải được phục vụ xong (code đồng bộ). Các yêu cầu nhỏ của chính khách đó, như thêm đường hay lấy ống hút, được làm ngay (microtask). Rồi mới tới người kế tiếp trong hàng (macrotask).

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự cơ bản

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

Timeout 0 ms được đăng ký **trước** Promise mà vẫn chạy sau cùng: mọi microtask chạy hết rồi mới tới macrotask. `.then` thứ hai chỉ vào hàng khi `.then` thứ nhất xong, và vẫn được chạy trong cùng lượt.

### Microtask chen giữa hai macrotask

@@code rounds.mjs

Kết quả của `rounds.mjs`:

@@out rounds.mjs

Sau **mỗi** macrotask, vòng lặp dọn sạch hàng microtask rồi mới lấy macrotask kế tiếp.

### Khi stack bị chiếm

@@code blocking.mjs

Kết quả của `blocking.mjs`:

@@out blocking.mjs

Số mili giây của `setTimeout` là thời gian chờ **tối thiểu**. Tới hạn mà stack còn bận thì vẫn phải đợi. Trên server, 100 ms bận như vậy là 100 ms **mọi** người dùng đều chờ.

## Cùng làm (We Do): await nằm ở đâu?

Đánh số thứ tự in trước khi chạy:

```js
async function load() {
  console.log('B');
  await null;
  console.log('D');
}

console.log('A');
setTimeout(() => console.log('E'), 0);
load();
console.log('C');
```

1. Dòng nào chạy đồng bộ? ____
2. Phần sau `await` vào hàng nào? ____
3. `E` vào hàng nào? ____

Gợi ý: hàm `async` chạy như hàm thường tới `await` đầu tiên.

Đáp án (`we_do.mjs`): `A`, `B`, `C` đồng bộ; `D` là microtask; `E` là macrotask.

@@out we_do.mjs

## Tự làm (You Do)

1. `you_do_1.mjs`: đoán thứ tự in. Một microtask thêm microtask khác thì cái mới chạy trước hay sau timeout?

   ```js
   setTimeout(() => console.log('timeout'), 0);
   queueMicrotask(() => {
     console.log('micro 1');
     queueMicrotask(() => console.log('micro 2'));
   });
   console.log('sync');
   ```

2. `you_do_2.mjs`: cộng ba triệu số nhưng cứ mỗi 1000 số lại nhường một lượt, để timer khác vẫn chạy được.

Kết quả của bài 1:

@@out you_do_1.mjs

Lời giải bài 2:

@@code you_do_2.mjs

@@out you_do_2.mjs

`setImmediate` (có trong Node.js) xếp callback vào lượt macrotask kế tiếp. Tính toán thật nặng thì đưa sang worker thread, học ở `nodejs/core#019`.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Tưởng `async` làm code chạy nền.** Vòng `while` trong `heavy` vẫn chiếm stack. `async` chỉ có tác dụng khi có thứ để **chờ**.
2. **Nhường bằng microtask.** `await null` lặp hàng nghìn vòng nhưng timer không chạy lần nào, vì hàng microtask phải cạn trước. Muốn nhường thật thì cần một macrotask.
3. **Dựa vào thứ tự của hai timer sát nhau.** `setTimeout(a, 1)` và `setTimeout(b, 0)` có thể chạy theo thứ tự nào cũng được. Cần thứ tự chắc chắn thì nối chúng bằng `await`.

# Tóm tắt

- Thứ tự: code đồng bộ, hết microtask, một macrotask, rồi lặp lại.
- `.then` và phần sau `await` là microtask; timer và I/O là macrotask.
- Thời gian của `setTimeout` là mức tối thiểu.
- Code tính toán lâu chặn tất cả, dù có `async`.

Bài tiếp theo: `032-project-async-fetcher`, gọi nhiều nguồn cùng lúc và hiển thị theo thứ tự.
=====QUIZ
# Quiz: Vòng lặp sự kiện

Trả lời mà không mở lại bài.

1. Mô tả ba bước của vòng lặp sự kiện.
2. Xếp vào microtask hay macrotask: `.then`, `setTimeout`, phần sau `await`, callback đọc file, `queueMicrotask`.
3. Đoán thứ tự in:

   ```js
   setTimeout(() => console.log('A'), 0);
   Promise.resolve().then(() => console.log('B'));
   (async () => { console.log('C'); await null; console.log('D'); })();
   console.log('E');
   ```

4. Đặt `setTimeout(fn, 50)` rồi chạy một vòng lặp mất 200 ms. `fn` chạy lúc nào?
5. Một microtask cứ thêm microtask mới mãi. Timer có chạy được không?
6. Thêm `async` vào hàm nén ảnh mất 3 giây CPU có giúp server trả lời người khác không? Vì sao?
7. Có hai cách nhường: `await null` và `await new Promise((r) => setImmediate(r))`. Cách nào cho timer cơ hội chạy?

<details><summary>Đáp án gợi ý</summary>

1. Chạy hết code đồng bộ; chạy hết microtask; chạy một macrotask rồi quay lại dọn microtask.
2. Microtask: `.then`, sau `await`, `queueMicrotask`. Macrotask: `setTimeout`, đọc file.
3. `C E B D A`.
4. Sau khoảng 200 ms, khi vòng lặp xong.
5. Không: hàng microtask không bao giờ cạn.
6. Không: phần tính toán vẫn chiếm luồng duy nhất. Cần worker thread hoặc tiến trình khác.
7. `setImmediate`: nó là macrotask.

</details>
