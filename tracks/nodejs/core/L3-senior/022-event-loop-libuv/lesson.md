---
title: "Event loop và libuv: các pha, nextTick và thread pool"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L2-mid/019-worker-threads
  - tracks/nodejs/javascript/L2-mid/031-event-loop-basics
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick
  - https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop
  - https://nodejs.org/api/process.html#processnexttickcallback-args
  - https://nodejs.org/api/cli.html#uv_threadpool_sizesize
  - https://nodejs.org/api/perf_hooks.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Kể các pha chính của event loop và dự đoán thứ tự `nextTick`, Promise, `setImmediate`, `setTimeout`.
2. Nói việc nào chạy trên thread pool của libuv, việc nào không.
3. Đo độ trễ của event loop trong một tiến trình đang chạy.
4. Sửa đoạn code chặn mọi request khác.

# Giải thích

Bài `nodejs/javascript#031` mô tả hai hàng đợi: microtask và macrotask. Trong Node.js, phần macrotask chia nhỏ hơn. Thư viện **libuv** chạy vòng lặp đó, và nó đi qua các **pha** theo thứ tự.

## Các pha cần nhớ

| Pha | Chạy gì |
|---|---|
| **poll** | Callback của I/O: file đọc xong, có dữ liệu mạng |
| **check** | Callback của `setImmediate` |
| **timers** | Callback của `setTimeout`, `setInterval` đã tới giờ |

Từ Node.js 20, timers chạy **sau** poll trong mỗi vòng.

Giữa hai callback bất kỳ, Node.js làm hết hai hàng nhỏ trước khi đi tiếp: hàng của `process.nextTick`, rồi tới hàng microtask (Promise).

## Thread pool

JavaScript của bạn chạy trên **một** luồng. Nhưng vài việc không có bản bất đồng bộ ở hệ điều hành, nên libuv giao cho một nhóm luồng riêng, mặc định **4** luồng:

- đọc ghi file, `dns.lookup`;
- `crypto.pbkdf2`, `scrypt`, `zlib` bản bất đồng bộ.

Kết nối mạng **không** dùng nhóm này; hệ điều hành tự báo khi có dữ liệu. Vì vậy Node.js giữ được hàng nghìn kết nối, nhưng chỉ băm được 4 mật khẩu cùng lúc.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thứ tự sau một lần đọc file

`phases.mjs`:

```javascript
import { readFile } from 'node:fs';

readFile(import.meta.filename, () => {
  console.log('1. poll phase: file is ready');
  setTimeout(() => console.log('5. timers phase'), 0);
  setImmediate(() => console.log('4. check phase'));
  Promise.resolve().then(() => console.log('3. promise'));
  process.nextTick(() => console.log('2. nextTick'));
});
```

```
1. poll phase: file is ready
2. nextTick
3. promise
4. check phase
5. timers phase
```

Callback của `readFile` chạy ở pha poll. Trước khi rời nó, Node.js làm hết `nextTick` rồi Promise. Pha kế tiếp là check, nên `setImmediate` chạy trước `setTimeout`.

Gọi `setTimeout(0)` và `setImmediate` ngoài I/O, ở cấp ngoài cùng của file, thì thứ tự **không xác định**. Đừng viết code dựa vào nó.

### Thread pool có 4 chỗ

`measure_thread_pool.sh` băm mật khẩu bằng `pbkdf2` bất đồng bộ (`samples/hash.mjs`), với 1, 4 và 8 việc. Một lần chạy trên máy viết bài:

```
1 job:                61 ms
4 jobs:               61 ms
8 jobs:               120 ms
8 jobs, 8 threads:    78 ms
```

4 việc gần bằng 1 việc: mỗi luồng một việc. 8 việc mất khoảng gấp đôi, vì bốn việc sau phải chờ. Tăng `UV_THREADPOOL_SIZE` lên 8 thì mọi việc lại chạy cùng lúc. Biến này phải đặt **trước khi** tiến trình khởi động.

### Đo độ trễ của event loop

`measure_delay.mjs` dùng `monitorEventLoopDelay`:

```javascript
import { monitorEventLoopDelay } from 'node:perf_hooks';
import { setTimeout as sleep } from 'node:timers/promises';

const delay = monitorEventLoopDelay({ resolution: 10 });
delay.enable();
await sleep(200);
const calm = delay.max / 1e6;
delay.reset();
await sleep(50);
const end = Date.now() + 150;
while (Date.now() < end);
await sleep(50);
console.log(`calm: max ${calm.toFixed(0)} ms, with a 150 ms loop: max ${(delay.max / 1e6).toFixed(0)} ms`);
if (delay.max / 1e6 < 100) process.exit(1);
```

```
calm: max 11 ms, with a 150 ms loop: max 156 ms
```

Con số này là một chỉ số tốt để theo dõi trên máy thật. Nó tăng nghĩa là có code đồng bộ chạy quá lâu, dù từng request trông vẫn bình thường.

## Cùng làm (We Do): cắt việc dài thành lát

Cộng một mảng rất lớn mà vẫn để request khác chen vào. Điền chỗ trống:

```javascript
export async function sumInSlices(numbers, sliceSize = 10_000) {
  let total = 0;
  for (let i = 0; i < numbers.length; i += sliceSize) {
    for (const n of numbers.slice(i, ____)) total += n;
    await new Promise(____);
  }
  return total;
}
```

Gợi ý: `await Promise.resolve()` có nhường chỗ cho I/O không? Hàm nào xếp việc vào pha check?

Đáp án (`we_do.mjs`):

```javascript
export async function sumInSlices(numbers, sliceSize = 10_000) {
  let total = 0;
  for (let i = 0; i < numbers.length; i += sliceSize) {
    for (const n of numbers.slice(i, i + sliceSize)) total += n;
    await new Promise(setImmediate);
  }
  return total;
}

const numbers = Array.from({ length: 200_000 }, (_, i) => i);
let otherWork = 0;
const timer = setInterval(() => otherWork++, 0);
const total = await sumInSlices(numbers);
clearInterval(timer);
console.log(total, '| other work ran in between:', otherWork > 0);
```

```
19999900000 | other work ran in between: true
```

`await Promise.resolve()` chỉ tạo microtask, mà microtask chạy hết trước khi vòng lặp đi tiếp, nên không nhường gì cả. Việc tính toán thật nặng thì chuyển sang worker thread (bài 019).

## Tự làm (You Do)

1. Đoán thứ tự in của `you_do.mjs` trước khi chạy:

```javascript
setTimeout(() => console.log('timeout 1'), 0);
setTimeout(() => {
  console.log('timeout 2');
  process.nextTick(() => console.log('tick from timeout 2'));
  Promise.resolve().then(() => console.log('promise from timeout 2'));
}, 0);
setTimeout(() => console.log('timeout 3'), 0);
```

2. Đoán: `nextTick` hay Promise chạy trước, khi cả hai được gọi ở cấp ngoài cùng của file `.mjs`? Còn file CommonJS?
3. Server có một endpoint xuất file nén bằng `zlib.gzipSync`. Viết lại cho không chặn.

Lời giải bài 1:

```
timeout 1
timeout 2
tick from timeout 2
promise from timeout 2
timeout 3
```

Hai việc nhỏ được làm ngay sau `timeout 2`, trước `timeout 3`.

Lời giải bài 2 (`order_cjs.sh`):

```
CommonJS:
nextTick
promise
ES module:
promise
nextTick
```

Trong ES module, phần thân file chạy bên trong một Promise, nên hàng microtask đang được xử lý dở và được làm nốt trước.

Lời giải bài 3: dùng `zlib.gzip` với callback, hoặc tốt hơn là `pipeline(source, zlib.createGzip(), response)`.

# Lỗi hay gặp

## 1. Dùng hàm `...Sync` trong server

```javascript
import { pbkdf2, pbkdf2Sync } from 'node:crypto';
import { createServer } from 'node:http';

const HASH = ['secret', 'salt', 400_000, 64, 'sha512'];
const server = createServer((request, response) => {
  if (request.url === '/sync') {
    pbkdf2Sync(...HASH);
    response.end();
  } else if (request.url === '/async') {
    pbkdf2(...HASH, () => response.end());
  } else {
    response.end();
  }
});
await new Promise((resolve) => server.listen(0, resolve));
const get = (path) => fetch(`http://localhost:${server.address().port}${path}`).then((r) => r.text());

for (const slow of ['/sync', '/async']) {
  const finished = [];
  await Promise.all([slow, '/fast'].map((path) => get(path).then(() => finished.push(path))));
  console.log('finished in this order:', finished.join(', '));
}
server.close();
```

```
finished in this order: /sync, /fast
finished in this order: /fast, /async
```

Vì sao: `pbkdf2Sync` chạy trên luồng JavaScript. Request `/fast` không cần làm gì mà vẫn phải chờ. Bản bất đồng bộ chạy trên thread pool, nên `/fast` về trước.

Sửa: `...Sync` chỉ dùng lúc khởi động hoặc trong script dòng lệnh.

## 2. Gọi `nextTick` lặp lại

```javascript
let ticks = 0;
const start = Date.now();
setTimeout(() => console.log(`timer asked for 0 ms, waited at least 50 ms: ${Date.now() - start >= 50}`), 0);

function again() {
  ticks++;
  if (Date.now() - start < 50) process.nextTick(again);
}
again();
```

```
timer asked for 0 ms, waited at least 50 ms: true
```

Vì sao: hàng `nextTick` phải **rỗng** thì vòng lặp mới đi tiếp. Tự thêm mình vào hàng là chặn luôn timer và I/O.

Sửa: dùng `setImmediate` khi muốn lặp lại việc.

## 3. Nghĩ rằng hàm `async` tự chạy ở luồng khác

`async function` chỉ là cú pháp cho Promise. Vòng lặp 2 giây bên trong nó vẫn chặn 2 giây.

Sửa: cắt lát, dùng API bất đồng bộ thật, hoặc worker thread.

# Tóm tắt

- Vòng lặp đi qua poll, check, timers; giữa các callback làm hết `nextTick` rồi microtask.
- Trong callback I/O, `setImmediate` chạy trước `setTimeout(0)`.
- Thread pool có 4 luồng cho file, DNS lookup, crypto, zlib; mạng không dùng nó.
- `await Promise.resolve()` không nhường chỗ cho I/O; `setImmediate` thì có.
- Theo dõi `monitorEventLoopDelay` để biết server có bị nghẽn.

Bài tiếp theo: `023-backpressure`, khi nơi nhận chậm hơn nơi gửi.
