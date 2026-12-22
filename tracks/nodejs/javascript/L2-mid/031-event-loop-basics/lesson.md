---
title: "Vòng lặp sự kiện: việc nào chạy trước?"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/030-async-await
status: verified
scene3d: null
sources:
  - https://javascript.info/event-loop
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model
  - https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick
video:
  youtube: null
  tiktok: null
---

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

```javascript
console.log('1. sync');

setTimeout(() => console.log('5. timeout (macrotask)'), 0);

Promise.resolve()
  .then(() => console.log('3. first then (microtask)'))
  .then(() => console.log('4. second then (microtask)'));

console.log('2. sync');
```

Kết quả của `demo.mjs`:

```
1. sync
2. sync
3. first then (microtask)
4. second then (microtask)
5. timeout (macrotask)
```

Timeout 0 ms được đăng ký **trước** Promise mà vẫn chạy sau cùng: mọi microtask chạy hết rồi mới tới macrotask. `.then` thứ hai chỉ vào hàng khi `.then` thứ nhất xong, và vẫn được chạy trong cùng lượt.

### Microtask chen giữa hai macrotask

```javascript
setTimeout(() => {
  console.log('timeout 1');
  Promise.resolve().then(() => console.log('  microtask from timeout 1'));
}, 0);

setTimeout(() => console.log('timeout 2'), 0);
```

Kết quả của `rounds.mjs`:

```
timeout 1
  microtask from timeout 1
timeout 2
```

Sau **mỗi** macrotask, vòng lặp dọn sạch hàng microtask rồi mới lấy macrotask kế tiếp.

### Khi stack bị chiếm

```javascript
const start = performance.now();
setTimeout(() => {
  const late = performance.now() - start;
  console.log('asked for 10 ms, waited at least 100 ms:', late >= 100);
}, 10);

while (performance.now() - start < 100) {
  // busy: nothing else can run
}
console.log('loop finished');
```

Kết quả của `blocking.mjs`:

```
loop finished
asked for 10 ms, waited at least 100 ms: true
```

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

```
A
B
C
D
E
```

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

```
sync
micro 1
micro 2
timeout
```

Lời giải bài 2:

```javascript
const nextTurn = () => new Promise((resolve) => setImmediate(resolve));

async function sumInPieces(count, pieceSize) {
  let total = 0;
  for (let n = 1; n <= count; n += 1) {
    total += n;
    if (n % pieceSize === 0) {
      await nextTurn();
    }
  }
  return total;
}

let ticks = 0;
const timer = setInterval(() => (ticks += 1), 1);
const total = await sumInPieces(3_000_000, 1_000);
clearInterval(timer);
console.log(total, 'the timer kept running:', ticks > 0);
```

```
4500001500000 the timer kept running: true
```

`setImmediate` (có trong Node.js) xếp callback vào lượt macrotask kế tiếp. Tính toán thật nặng thì đưa sang worker thread, học ở `nodejs/core#019`.

# Lỗi hay gặp

```javascript
let ticks = 0;
const timer = setInterval(() => (ticks += 1), 1);

async function heavy() {
  const start = performance.now();
  while (performance.now() - start < 50) {
    // async does not make this part asynchronous
  }
}
await heavy();
console.log('ticks during an async but busy function:', ticks);

let rounds = 0;
async function starve() {
  const start = performance.now();
  while (performance.now() - start < 50) {
    await null;
    rounds += 1;
  }
}
await starve();
clearInterval(timer);
console.log('await null ran many rounds:', rounds > 100, '| ticks still:', ticks);
```

Kết quả của `misconceptions.mjs`:

```
ticks during an async but busy function: 0
await null ran many rounds: true | ticks still: 0
```

1. **Tưởng `async` làm code chạy nền.** Vòng `while` trong `heavy` vẫn chiếm stack. `async` chỉ có tác dụng khi có thứ để **chờ**.
2. **Nhường bằng microtask.** `await null` lặp hàng nghìn vòng nhưng timer không chạy lần nào, vì hàng microtask phải cạn trước. Muốn nhường thật thì cần một macrotask.
3. **Dựa vào thứ tự của hai timer sát nhau.** `setTimeout(a, 1)` và `setTimeout(b, 0)` có thể chạy theo thứ tự nào cũng được. Cần thứ tự chắc chắn thì nối chúng bằng `await`.

# Tóm tắt

- Thứ tự: code đồng bộ, hết microtask, một macrotask, rồi lặp lại.
- `.then` và phần sau `await` là microtask; timer và I/O là macrotask.
- Thời gian của `setTimeout` là mức tối thiểu.
- Code tính toán lâu chặn tất cả, dù có `async`.

Bài tiếp theo: `032-project-async-fetcher`, gọi nhiều nguồn cùng lúc và hiển thị theo thứ tự.
