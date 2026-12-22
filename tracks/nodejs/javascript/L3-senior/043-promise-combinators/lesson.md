---
title: "Nhiều Promise cùng lúc: all, allSettled, race, any và hủy"
track: nodejs/javascript
level: L3
prereqs:
  - tracks/nodejs/javascript/L2-mid/031-event-loop-basics
  - tracks/nodejs/javascript/L2-mid/032-project-async-fetcher
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/any
  - https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static
  - https://developer.mozilla.org/en-US/docs/Web/API/AbortController
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng một trong bốn hàm gộp Promise theo yêu cầu.
2. Đặt hạn giờ bằng `AbortSignal.timeout` và thật sự dừng công việc.
3. Giới hạn số việc chạy cùng lúc.
4. Giải thích chuyện gì xảy ra với các việc còn lại khi `Promise.all` thất bại.

# Giải thích

Bài 030 dùng `await` cho từng việc. Ba việc không liên quan nhau mà chờ lần lượt thì tổng thời gian là tổng cả ba. Khởi động cùng lúc thì chỉ bằng việc chậm nhất.

## Promise chạy từ lúc được tạo

Gọi hàm `async` là việc **bắt đầu ngay**. `await` chỉ là chờ kết quả. Vì vậy các hàm gộp dưới đây không khởi động gì; chúng chỉ quyết định **chờ thế nào**.

| Hàm | Xong khi | Thất bại khi |
|---|---|---|
| `Promise.all` | tất cả thành công | **một** việc lỗi |
| `Promise.allSettled` | tất cả kết thúc, kể cả lỗi | không bao giờ |
| `Promise.race` | việc đầu tiên kết thúc và thành công | việc đầu tiên kết thúc và lỗi |
| `Promise.any` | việc đầu tiên **thành công** | tất cả đều lỗi |

## Hủy

Promise không tự hủy được. Muốn dừng, công việc phải **lắng nghe** một tín hiệu. `AbortController` tạo tín hiệu, `signal` được truyền vào công việc, và `controller.abort()` phát lệnh dừng. `fetch` và nhiều API của Node.js đã nhận
sẵn `signal`.

# Ví dụ

`fake.mjs` giả lập một lần gọi mạng, có thể lỗi và có thể hủy:

```javascript
/** Finish after `ms`, with a value or an error. Stop early when the signal aborts. */
export function work(name, ms, { fail = false, signal } = {}) {
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => {
      signal?.removeEventListener('abort', stop);
      if (fail) reject(new Error(`${name} failed`));
      else resolve(name);
    }, ms);
    function stop() {
      clearTimeout(timer);
      reject(signal.reason);
    }
    if (signal?.aborted) stop();
    else signal?.addEventListener('abort', stop, { once: true });
  });
}
```

Khi bị hủy, nó dọn `setTimeout` rồi `reject` với `signal.reason`. Khi xong bình thường, nó gỡ listener để tín hiệu dùng lâu dài không giữ rác.

## Ví dụ mẫu (I Do)

### Bốn hàm gộp

`demo.mjs`:

```javascript
import { work } from './fake.mjs';

const start = performance.now();
console.log('all:', await Promise.all([work('users', 100), work('orders', 50), work('prices', 80)]));
console.log('took about as long as the slowest:', performance.now() - start < 200);

const settled = await Promise.allSettled([work('users', 20), work('ads', 10, { fail: true })]);
for (const result of settled) {
  console.log('allSettled:', result.status, result.status === 'fulfilled' ? result.value : result.reason.message);
}

console.log('race:', await Promise.race([work('slow', 50), work('fast', 5)]));
console.log('any:', await Promise.any([work('mirror 1', 5, { fail: true }), work('mirror 2', 20)]));
```

```
all: [ 'users', 'orders', 'prices' ]
took about as long as the slowest: true
allSettled: fulfilled users
allSettled: rejected ads failed
race: fast
any: mirror 2
```

- `all` trả kết quả theo thứ tự **đầu vào**, dù `orders` xong trước.
- `allSettled` trả danh sách object có `status`, kèm `value` hoặc `reason`.
- `any` bỏ qua máy đầu tiên vì nó lỗi. Dùng `race` ở đây thì sẽ nhận lỗi đó.

### Hạn giờ

`timeout.mjs`:

```javascript
import { work } from './fake.mjs';

for (const ms of [20, 500]) {
  try {
    console.log(await work(`report in ${ms}ms`, ms, { signal: AbortSignal.timeout(100) }));
  } catch (error) {
    console.log(`${error.name}: gave up on ${ms}ms`);
  }
}
```

```
report in 20ms
TimeoutError: gave up on 500ms
```

`AbortSignal.timeout(100)` tự phát lệnh dừng sau 100 ms, và lỗi có tên `TimeoutError`. Với `fetch`, viết `fetch(url, { signal: AbortSignal.timeout(5000) })`.

## Cùng làm (We Do): trang không chết vì quảng cáo

Trang có hồ sơ và quảng cáo. Quảng cáo hỏng thì vẫn phải hiện hồ sơ. Điền chỗ trống:

```javascript
export async function loadPage(parts) {
  const names = Object.keys(parts);
  const results = await Promise.____(names.map((name) => parts[name]()));
  const page = { data: {}, errors: {} };
  results.forEach((result, i) => {
    if (result.status === '____') page.data[names[i]] = result.____;
    else page.errors[names[i]] = result.____.message;
  });
  return page;
}
```

Gợi ý: hàm nào không bao giờ thất bại? Nó trả về giá trị trần hay có bọc thêm?

Đáp án (`we_do.mjs`):

```javascript
import { work } from './fake.mjs';

export async function loadPage(parts) {
  const names = Object.keys(parts);
  const results = await Promise.allSettled(names.map((name) => parts[name]()));
  const page = { data: {}, errors: {} };
  results.forEach((result, i) => {
    if (result.status === 'fulfilled') page.data[names[i]] = result.value;
    else page.errors[names[i]] = result.reason.message;
  });
  return page;
}

console.log(await loadPage({
  profile: () => work('Lan', 10),
  ads: () => work('ads', 5, { fail: true }),
}));
```

```
{ data: { profile: 'Lan' }, errors: { ads: 'ads failed' } }
```

## Tự làm (You Do)

1. `allOrCancel(tasks)`: như `Promise.all`, nhưng một việc lỗi thì hủy các việc còn lại. Mỗi `task` là hàm nhận `signal`.
2. `mapLimit(items, limit, fn)`: xử lý danh sách dài, mỗi lúc chạy tối đa `limit` việc, giữ thứ tự kết quả.
3. Với mỗi tình huống, chọn hàm gộp: a) cần cả giá và tồn kho mới tính được tiền; b) gửi thông báo cho 100 người, báo lại ai lỗi; c) hỏi ba máy chủ giống nhau, lấy câu trả lời tốt đầu tiên.

Lời giải bài 1 và 2 (`youDo.mjs`, kiểm tra bằng `combinators.test.mjs`):

```javascript
/** Exercise 1: like Promise.all, but cancel the others when one fails. */
export async function allOrCancel(tasks) {
  const controller = new AbortController();
  try {
    return await Promise.all(tasks.map((task) => task(controller.signal)));
  } catch (error) {
    controller.abort(error);
    throw error;
  }
}

/** Exercise 2: run at most `limit` tasks at the same time, keep the order of the results. */
export async function mapLimit(items, limit, fn) {
  const results = new Array(items.length);
  let next = 0;
  async function worker() {
    while (next < items.length) {
      const index = next++;
      results[index] = await fn(items[index], index);
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, worker));
  return results;
}
```

Ở bài 2, có `limit` "người làm" cùng lấy việc từ một biến `next`. JavaScript chạy một luồng, và giữa đọc `next` với tăng nó không có `await`, nên không ai lấy trùng.

Lời giải bài 3: a) `all`, b) `allSettled`, c) `any`.

# Lỗi hay gặp

## 1. `await` trong vòng lặp cho những việc độc lập

```javascript
import { work } from './fake.mjs';

async function timed(action) {
  const start = performance.now();
  await action();
  return performance.now() - start;
}

const names = ['a', 'b', 'c', 'd'];
const oneByOne = await timed(async () => {
  for (const name of names) await work(name, 40);
});
const together = await timed(() => Promise.all(names.map((name) => work(name, 40))));
console.log('loop waits for each:', oneByOne > 150, '| together:', together < 100);
```

```
loop waits for each: true | together: true
```

Vì sao: việc sau chỉ bắt đầu khi việc trước xong.

Sửa: `Promise.all(items.map(...))`. Danh sách dài thì dùng `mapLimit`, kẻo mở hàng nghìn kết nối. Nếu việc sau **cần** kết quả của việc trước thì vòng lặp là đúng.

## 2. Tưởng `Promise.all` thất bại thì mọi thứ dừng

```javascript
import { work } from './fake.mjs';

const log = [];
const jobs = [
  work('users', 10),
  work('ads', 20, { fail: true }),
  work('orders', 40).then((name) => log.push(name)),
];
try {
  await Promise.all(jobs);
} catch (error) {
  console.log('caught:', error.message, '| orders done yet?', log.includes('orders'));
}
await new Promise((resolve) => setTimeout(resolve, 50));
console.log('nobody stopped it:', log);
```

```
caught: ads failed | orders done yet? false
nobody stopped it: [ 'orders' ]
```

Vì sao: `all` chỉ thôi chờ. Các việc khác vẫn chạy và vẫn ghi dữ liệu.

Sửa: truyền `signal` như `allOrCancel`, hoặc dùng `allSettled` khi cần biết kết cục của từng việc.

## 3. Dùng `Promise.race` làm hạn giờ

```javascript
let finished = false;

function slowSave() {
  return new Promise((resolve) => setTimeout(() => { finished = true; resolve(); }, 60));
}
const timeout = new Promise((_, reject) => setTimeout(reject, 20, new Error('too slow')));

await Promise.race([slowSave(), timeout]).catch((error) => console.log(error.message, '| saved:', finished));
await new Promise((resolve) => setTimeout(resolve, 80));
console.log('a moment later | saved:', finished);
```

```
too slow | saved: false
a moment later | saved: true
```

Vì sao: người dùng thấy "too slow" và bấm lưu lần nữa, trong khi lần đầu vẫn lưu xong. Kết quả là hai bản ghi.

Sửa: dùng `AbortSignal.timeout` để dừng thật. Với lệnh ghi từ xa, còn cần khóa chống trùng, vì máy chủ có thể đã nhận lệnh trước khi bạn hủy.

# Tóm tắt

- Promise chạy từ lúc tạo; các hàm gộp chỉ quyết định cách chờ.
- Cần tất cả: `all`. Cần báo cáo từng việc: `allSettled`. Cần một kết quả tốt: `any`.
- Hủy cần công việc lắng nghe `signal`.
- Danh sách dài thì giới hạn số việc chạy cùng lúc.
- `all` thất bại không làm các việc khác dừng.

Bài tiếp theo: `044-functional-patterns`, viết hàm nhỏ, không gây bất ngờ, và ghép chúng lại.
