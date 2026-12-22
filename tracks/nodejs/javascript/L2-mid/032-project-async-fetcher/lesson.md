---
title: "Mini-project: tải nhiều nguồn cùng lúc"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/028-callbacks
  - tracks/nodejs/javascript/L2-mid/029-promises
  - tracks/nodejs/javascript/L2-mid/030-async-await
  - tracks/nodejs/javascript/L2-mid/031-event-loop-basics
status: verified
scene3d: null
sources:
  - https://javascript.info/async
  - https://developer.mozilla.org/en-US/docs/Web/API/AbortController
  - https://nodejs.org/docs/latest-v22.x/api/timers.html#timers-promises-api
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gọi nhiều nguồn cùng lúc, có giới hạn, và hiển thị kết quả theo thứ tự ban đầu.
2. Để một nguồn hỏng không làm mất kết quả của nguồn khác.
3. Đặt giới hạn thời gian và **hủy** lời gọi quá hạn bằng `AbortController`.
4. Viết test cho thứ tự, giới hạn và lỗi mà không cần mạng.

# Giải thích

Trang tổng quan cần thời tiết, tin tức, chứng khoán và một câu nói hay. Bốn nguồn độc lập, nguồn nào cũng có thể chậm hoặc hỏng.

Yêu cầu:

1. Gọi cùng lúc, nhưng không quá `limit` lời gọi.
2. Mỗi lời gọi có giới hạn thời gian; lỗi thì thử lại vài lần.
3. Trả về kết quả của **mọi** nguồn, đúng thứ tự đưa vào.
4. Báo tiến độ ngay khi từng nguồn xong.

## Thứ tự xong và thứ tự hiển thị

Nguồn nào nhanh thì xong trước, và thứ tự đó thay đổi mỗi lần chạy. Người xem thì muốn bố cục cố định. Cách giải: mỗi việc nhớ **chỉ số** của nó và ghi kết quả vào đúng ô, `results[index] = ...`, không dùng `push`.

## Hết giờ khác với đã hủy

`Promise.race` với một timer chỉ khiến **ta** ngừng chờ. Lời gọi kia vẫn chạy, vẫn giữ kết nối. **`AbortController`** gửi tín hiệu hủy: hàm nhận `signal` và tự dừng. `fetch` và nhiều API của Node.js hỗ trợ sẵn `signal`.

# Ví dụ

## Ví dụ mẫu (I Do): `fetchAll.mjs`

```javascript
// module: used by demo.mjs and the tests
export class TimeoutError extends Error {
  name = 'TimeoutError';
}

/**
 * Load every source with a limit on concurrent calls.
 * Always resolves, with one { name, ok, value | error, attempts } per source, in input order.
 */
export async function fetchAll(sources, { limit = 3, timeout = 1000, retries = 1, onDone = () => {} } = {}) {
  const results = new Array(sources.length);
  let next = 0;

  async function worker() {
    while (next < sources.length) {
      const index = next;
      next += 1;
      results[index] = await fetchOne(sources[index], timeout, retries);
      onDone(results[index]);
    }
  }

  await Promise.all(Array.from({ length: Math.min(limit, sources.length) }, worker));
  return results;
}

async function fetchOne({ name, load }, timeout, retries) {
  for (let attempts = 1; ; attempts += 1) {
    const controller = new AbortController();
    try {
      const value = await withTimeout(load(controller.signal), timeout);
      return { name, ok: true, value, attempts };
    } catch (error) {
      controller.abort();
      if (attempts > retries) {
        return { name, ok: false, error, attempts };
      }
    }
  }
}

function withTimeout(promise, ms) {
  let timer;
  const expired = new Promise((resolve, reject) => {
    timer = setTimeout(() => reject(new TimeoutError(`no answer after ${ms} ms`)), ms);
  });
  return Promise.race([promise, expired]).finally(() => clearTimeout(timer));
}
```

Lý do của từng quyết định:

- Mỗi nguồn là `{ name, load }`. `load` là một **hàm**, vì thử lại nghĩa là phải gọi lại (bài 029).
- `fetchOne` không bao giờ thất bại: nó trả về `{ ok: false, error }`. Nhờ vậy `Promise.all` luôn chạy trọn.
- `limit` công nhân cùng lấy việc từ biến `next`, như bài 030.
- `finally(() => clearTimeout(timer))`: không dọn timer thì chương trình còn treo lại chờ nó dù đã xong việc.

Dùng thử với nguồn giả (`demo.mjs`). `node:timers/promises` có sẵn hàm chờ hỗ trợ `signal`:

```javascript
import { setTimeout as wait } from 'node:timers/promises';
import { fetchAll } from './fetchAll.mjs';

let newsCalls = 0;
const sources = [
  { name: 'weather', load: (signal) => wait(60, '28°C', { signal }) },
  {
    name: 'news',
    load: async () => {
      newsCalls += 1;
      if (newsCalls === 1) throw new Error('connection reset');
      return '3 tin mới';
    },
  },
  { name: 'stocks', load: (signal) => wait(5000, 'never', { signal }) },
  { name: 'quote', load: (signal) => wait(5, 'Học mỗi ngày', { signal }) },
];

const results = await fetchAll(sources, {
  limit: 4,
  timeout: 100,
  onDone: ({ name }) => console.log('done:', name),
});

console.log('---');
for (const { name, ok, value, error, attempts } of results) {
  console.log(`${name}: ${ok ? value : `lỗi (${error.name})`}, ${attempts} lần gọi`);
}
```

```
done: news
done: quote
done: weather
done: stocks
---
weather: 28°C, 1 lần gọi
news: 3 tin mới, 2 lần gọi
stocks: lỗi (TimeoutError), 2 lần gọi
quote: Học mỗi ngày, 1 lần gọi
```

Phần trên vạch là thứ tự **xong**; phần dưới là thứ tự **đưa vào**. `news` lỗi một lần rồi thành công. `stocks` hết giờ cả hai lần, và ba nguồn còn lại vẫn đủ.

## Cùng làm (We Do): test giới hạn

```js
let active = 0;
let busiest = 0;
const load = async () => {
  active += 1;
  busiest = ____;
  await wait(3);
  ____;
};
await fetchAll(/* 7 sources using load */, { limit: 3 });
assert.____(busiest, 3);
```

Gợi ý: kiểm tra `busiest <= 3` có phát hiện được code chạy từng cái một không?

Đáp án nằm trong `fetchAll.test.mjs`: `Math.max(busiest, active)`, `active -= 1`, `equal`.

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { setTimeout as wait } from 'node:timers/promises';
import { TimeoutError, fetchAll } from './fetchAll.mjs';

const source = (name, load) => ({ name, load });

test('keeps input order even when later sources finish first', async () => {
  const finished = [];
  const results = await fetchAll([source('slow', () => wait(20, 1)), source('fast', () => wait(1, 2))], {
    onDone: ({ name }) => finished.push(name),
  });
  assert.deepEqual(results.map(({ value }) => value), [1, 2]);
  assert.deepEqual(finished, ['fast', 'slow']);
});

test('one failure does not lose the others', async () => {
  const results = await fetchAll(
    [source('bad', async () => { throw new Error('down'); }), source('good', async () => 'ok')],
    { retries: 2 },
  );
  assert.deepEqual(results.map(({ ok, attempts }) => [ok, attempts]), [[false, 3], [true, 1]]);
  assert.equal(results[0].error.message, 'down');
});

test('uses the limit, no more and no less', async () => {
  let active = 0;
  let busiest = 0;
  const load = async () => {
    active += 1;
    busiest = Math.max(busiest, active);
    await wait(3);
    active -= 1;
  };
  await fetchAll(Array.from({ length: 7 }, (_, i) => source(`s${i}`, load)), { limit: 3 });
  assert.equal(busiest, 3);
});

test('a timeout aborts the call', async () => {
  let aborted = false;
  const load = (signal) => {
    signal.addEventListener('abort', () => { aborted = true; });
    return wait(5000, null, { signal });
  };
  const [result] = await fetchAll([source('stuck', load)], { timeout: 5, retries: 0 });
  assert.ok(result.error instanceof TimeoutError);
  assert.ok(aborted);
});

test('no sources', async () => {
  assert.deepEqual(await fetchAll([]), []);
});
```

## Tự làm (You Do)

1. Thêm thời gian chờ tăng dần giữa các lần thử lại (bài 030).
2. Cho phép người dùng bấm "Hủy tất cả": `fetchAll` nhận thêm `signal` từ ngoài. Các nguồn chưa bắt đầu xử lý thế nào?
3. Chỉ thử lại lỗi mạng và hết giờ, không thử lại lỗi 404. Thêm tùy chọn `shouldRetry(error)`.
4. Thay nguồn giả bằng `fetch('https://...', { signal })`. Nhớ rằng `fetch` **không** ném lỗi khi máy chủ trả về 404 hay 500; phải tự kiểm tra `response.ok`.

Gợi ý bài 2: trong `worker`, dừng vòng lặp khi `signal.aborted`, và ghi kết quả `{ ok: false }` cho những nguồn còn lại, để người đọc biết chúng bị hủy chứ không phải bị quên.

# Lỗi hay gặp

```javascript
import { setTimeout as wait } from 'node:timers/promises';

const results = [];
await Promise.all([
  wait(10, 'weather').then((value) => results.push(value)),
  wait(1, 'news').then((value) => results.push(value)),
]);
console.log('push in finishing order:', results);

let finished = false;
const slow = wait(20).then(() => {
  finished = true;
});
await Promise.race([slow, wait(1)]);
console.log('race returned, slow finished:', finished);
await slow;
console.log('but it was still running:', finished);
```

Kết quả của `misconceptions.mjs`:

```
push in finishing order: [ 'news', 'weather' ]
race returned, slow finished: false
but it was still running: true
```

1. **Dùng `push` để gom kết quả.** Kết quả nằm theo thứ tự xong, nên thời tiết hiện vào ô tin tức.
2. **Tưởng `race` hủy việc còn lại.** Nó vẫn chạy ngầm. Cần `AbortController`.
3. **Dùng `Promise.all` trên các lời gọi có thể thất bại.** Một nguồn hỏng làm mất cả trang. Bọc từng nguồn lại, hoặc dùng `allSettled`.
4. **Thử lại vô hạn.** Máy chủ đang quá tải sẽ không bao giờ hồi phục. Luôn có số lần tối đa.

# Tóm tắt

- Ghi kết quả theo chỉ số để giữ thứ tự.
- Mỗi nguồn tự báo thành công hay lỗi, không ném ra ngoài.
- Giới hạn số lời gọi đồng thời, thời gian chờ và số lần thử lại.
- Hết giờ thì phải hủy bằng `AbortController`, không chỉ ngừng chờ.

Bài tiếp theo: `033-debugging-and-testing`, tìm lỗi có phương pháp và viết test đầu tiên.
