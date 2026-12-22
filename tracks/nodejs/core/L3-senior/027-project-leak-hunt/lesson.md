---
title: "Mini-project: săn rò rỉ bộ nhớ từ triệu chứng tới bằng chứng"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L3-senior/024-profiling-performance
  - tracks/nodejs/core/L3-senior/025-memory-gc
  - tracks/nodejs/core/L3-senior/026-security-dependencies
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/diagnostics/memory/understanding-and-tuning-memory
  - https://nodejs.org/en/learn/diagnostics/memory/using-heap-snapshot
  - https://nodejs.org/api/events.html#emittersetmaxlistenersn
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tái hiện một vụ rò rỉ bằng script chạy trong vài giây.
2. Tìm ai đang giữ object, kể cả khi có nhiều nguyên nhân cùng lúc.
3. Sửa và chứng minh bằng con số trước, sau.
4. Viết test giữ cho rò rỉ không quay lại.

# Giải thích

Báo cáo sự cố: "Dịch vụ báo cáo chạy tốt, nhưng cứ hai ngày phải khởi động lại vì hết bộ nhớ."

Hai ngày là quá lâu để thử. Quy trình:

1. **Tái hiện nhanh**: lặp lại một việc hàng nghìn lần.
2. **Đo theo vòng**: dọn rác, ghi bộ nhớ sau mỗi vòng. Đường thẳng đi lên là rò rỉ.
3. **Tìm người giữ**: snapshot và retainers.
4. **Sửa từng nguyên nhân**, đo lại sau mỗi lần.
5. **Khóa lại** bằng test.

Bước 4 quan trọng vì rò rỉ hay có **nhiều** nguyên nhân. Sửa một, thấy vẫn tăng, rồi kết luận sửa sai, là cái bẫy quen thuộc.

# Ví dụ

## Ví dụ mẫu (I Do)

### Nghi phạm

`app.mjs`:

```javascript
import { EventEmitter } from 'node:events';

export class Report {
  constructor(id) {
    this.id = id;
    this.rows = Array.from({ length: 200 }, (_, n) => ({ n }));
  }
}

/** The app under investigation. It works, and it leaks in two places. */
export function createLeakyApp() {
  const prices = new EventEmitter();
  prices.setMaxListeners(0);
  const cache = new Map();

  return {
    prices,
    handle(url) {
      const report = new Report(url);
      cache.set(url, report);
      prices.on('change', () => { report.stale = true; });
      return report.rows.length;
    },
  };
}
```

Đọc code thì mỗi dòng đều có lý do. `setMaxListeners(0)` đáng ngờ: ai đó đã tắt cảnh báo "possible EventEmitter memory leak" của Node.js thay vì tìm nguyên nhân.

### Bước 1 và 2: đo

`probe.mjs`:

```javascript
/** Measure live memory after rounds of the same work. Needs --expose-gc. */
export function probe(work, { rounds = 6, perRound = 300 } = {}) {
  const megabytes = [];
  for (let round = 0; round < rounds; round++) {
    for (let i = 0; i < perRound; i++) work(round * perRound + i);
    gc();
    megabytes.push(process.memoryUsage().heapUsed / 1024 / 1024);
  }
  return megabytes;
}

/** Growth per round, ignoring the first round, where caches fill up. */
export function slope(megabytes) {
  return (megabytes.at(-1) - megabytes[1]) / (megabytes.length - 2);
}

export const isLeaking = (megabytes, limit = 0.2) => slope(megabytes) > limit;
```

Vòng đầu bị bỏ qua, vì lúc đó bộ nhớ đệm đang đầy dần và V8 đang biên dịch code.

`samples/hunt.mjs` gửi 1800 request, chỉ có 20 đường dẫn khác nhau, mỗi lần một `?visit=` khác. Số MB sau mỗi vòng, chạy với `--numbers` trên máy viết bài:

```
leaky 6.0 8.4 10.7 13.1 15.5 17.9
fixed 3.9 3.9 3.9 3.9 3.9 3.9
```

Bản lỗi tăng đều khoảng 2,4 MB cho 300 request, tức 8 KB mỗi request.

### Bước 3: ai giữ `Report`?

`who_holds.mjs` đọc snapshot, tìm mọi thứ trỏ tới object `Report`:

```javascript
import { json } from 'node:stream/consumers';
import { getHeapSnapshot } from 'node:v8';

import { createLeakyApp } from './app.mjs';

/** Count what points at the objects of one class: "<kind> <edge name>". */
async function holders(className) {
  const { snapshot, nodes, edges, strings } = await json(getHeapSnapshot());
  const { node_fields: nf, node_types: nt, edge_fields: ef, edge_types: et } = snapshot.meta;
  const at = (i, field) => nodes[i + nf.indexOf(field)];
  const counts = new Map();
  let edge = 0;
  for (let i = 0; i < nodes.length; i += nf.length) {
    for (let e = 0; e < at(i, 'edge_count'); e++, edge += ef.length) {
      const target = edges[edge + ef.indexOf('to_node')];
      if (strings[at(target, 'name')] !== className || nt[0][at(target, 'type')] !== 'object') continue;
      const kind = et[0][edges[edge + ef.indexOf('type')]];
      if (kind === 'weak') continue;
      const holder = `${nt[0][at(i, 'type')]} ${strings[at(i, 'name')]}`;
      counts.set(holder, (counts.get(holder) ?? 0) + 1);
    }
  }
  return [...counts].filter(([, count]) => count >= 100).map(([name]) => name).sort();
}

const app = createLeakyApp();
for (let i = 0; i < 100; i++) app.handle(`/report?visit=${i}`);
console.log(await holders('Report'));
```

```
[ 'array ', 'object system / Context' ]
```

Có **hai** loại người giữ:

- `array`: bảng bên trong của `Map`, tức `cache`;
- `system / Context`: vùng biến của closure, tức listener `change` đang nhớ `report`.

### Bước 4: sửa một nửa

`samples/half_fixed.mjs` giới hạn `cache` còn 50 mục mà để nguyên listener (`half_fixed.sh`):

```
cache limited, still leaking? true | cache size: 50
```

`cache` đã nhỏ, bộ nhớ vẫn tăng. Nếu ở bước 3 chỉ dừng ở người giữ đầu tiên, ta sẽ mắc kẹt tại đây.

### Bản sửa đủ

`fixed_app.mjs`:

```javascript
import { EventEmitter } from 'node:events';

import { Report } from './app.mjs';

const MAX_CACHED = 50;

export function createApp() {
  const prices = new EventEmitter();
  const cache = new Map();
  prices.on('change', () => cache.clear());

  return {
    prices,
    handle(url) {
      const key = new URL(url, 'http://localhost').pathname;
      let report = cache.get(key);
      if (!report) {
        report = new Report(key);
        cache.set(key, report);
        if (cache.size > MAX_CACHED) cache.delete(cache.keys().next().value);
      }
      return report.rows.length;
    },
  };
}
```

- Khóa là đường dẫn, bỏ `?visit=`. Trước đó mỗi lượt xem tạo một mục mới, nên bộ nhớ đệm **chưa từng** trúng lần nào.
- Giới hạn 50 mục.
- Một listener duy nhất cho cả ứng dụng, xóa bộ nhớ đệm khi giá đổi.

`hunt.sh` so hai bản:

```
leaky: leaking? true, listeners: 1800
fixed: leaking? false, listeners: 1
```

## Cùng làm (We Do): test giữ bộ nhớ phẳng

Điền chỗ trống:

```javascript
test('the fixed app keeps its memory flat', () => {
  const app = createApp();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${____}`))), ____);
  assert.equal(app.prices.listenerCount('change'), ____);
});

test('the test itself can see a leak', () => {
  const app = ____();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${i}`))), ____);
});
```

Gợi ý: test thứ hai trông thừa. Nếu `probe` bị hỏng và luôn trả "không rò rỉ" thì test nào phát hiện?

Đáp án (`samples/leak.test.mjs`, chạy qua `leak_test.sh` với cờ `--expose-gc`):

```javascript
import assert from 'node:assert/strict';
import { test } from 'node:test';

import { createLeakyApp } from '../app.mjs';
import { createApp } from '../fixed_app.mjs';
import { isLeaking, probe, slope } from '../probe.mjs';

test('the fixed app keeps its memory flat', () => {
  const app = createApp();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${i}`))), false);
  assert.equal(app.prices.listenerCount('change'), 1);
});

test('the test itself can see a leak', () => {
  const app = createLeakyApp();
  assert.equal(isLeaking(probe((i) => app.handle(`/report/${i}`))), true);
});

test('both apps give the same answer, and a price change clears the cache', () => {
  assert.equal(createApp().handle('/report/1'), createLeakyApp().handle('/report/1'));
});

test('slope ignores the first round', () => {
  assert.equal(slope([1, 10, 10, 10]), 0);
  assert.equal(slope([1, 10, 11, 12]), 1);
});
```

```
leak test passed
```

## Tự làm (You Do)

1. Thêm một rò rỉ thứ ba vào `app.mjs`: mảng `history` ở cấp module ghi lại mọi URL. `who_holds.mjs` có thấy không? Vì sao?
2. Đổi `Report` để giữ một `Buffer` 100 KB. Cập nhật `probe` để bắt được loại rò rỉ này.
3. Viết báo cáo sự cố nửa trang: triệu chứng, nguyên nhân, bằng chứng, cách sửa, cách phòng.

Gợi ý kiểm tra: bài 1, không thấy, vì nó giữ chuỗi chứ không giữ `Report`; phải so số lượng mọi loại như bài 025. Bài 2, cộng thêm `process.memoryUsage().arrayBuffers`.

# Lỗi hay gặp

## 1. Tắt cảnh báo thay vì đọc nó

`setMaxListeners(0)` làm im cảnh báo ở listener thứ 11, tín hiệu sớm nhất của vụ này.

Sửa: tìm chỗ đăng ký lặp. Chỉ nâng giới hạn khi số listener thật sự có lý do và có chặn trên.

## 2. Đo mà không dọn rác trước

Không gọi `gc()` thì con số lẫn rác chưa dọn, lên xuống thất thường, và kết luận kiểu gì cũng được.

Sửa: chạy với `--expose-gc` và gọi `gc()` trước mỗi lần ghi số. Chỉ trong phép đo.

## 3. Đặt lịch khởi động lại mỗi đêm

Che được triệu chứng, cho tới khi lượng khách tăng gấp ba và nó sập giữa trưa.

Sửa: khởi động lại để qua cơn, đồng thời mở việc tìm nguyên nhân.

# Tóm tắt

- Biến "hai ngày" thành "vài giây" bằng cách lặp lại một việc.
- Đo theo vòng, sau khi dọn rác, bỏ vòng đầu.
- Liệt kê **mọi** người giữ trước khi sửa.
- Sửa xong phải có số trước và sau.
- Test rò rỉ cần một ca chứng minh rằng nó phát hiện được rò rỉ.

Bài tiếp theo: `028-production-runtime`, chuẩn bị tiến trình cho máy thật.
