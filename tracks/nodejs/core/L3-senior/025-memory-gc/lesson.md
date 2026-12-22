---
title: "Bộ nhớ và GC: đọc heap snapshot, tìm rò rỉ"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L3-senior/024-profiling-performance
  - tracks/nodejs/javascript/L3-senior/045-memory-references
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/diagnostics/memory/using-heap-snapshot
  - https://nodejs.org/en/learn/diagnostics/memory/understanding-and-tuning-memory
  - https://nodejs.org/api/v8.html#v8getheapsnapshotoptions
  - https://nodejs.org/api/process.html#processmemoryusage
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích các con số của `process.memoryUsage()`.
2. So hai heap snapshot để tìm loại object tăng bất thường.
3. Phân biệt rò rỉ thật với bộ nhớ đang chờ được dọn.
4. Viết bộ nhớ đệm có hạn về số lượng và thời gian.

# Giải thích

Bài `nodejs/javascript#045` cho biết object sống khi còn đường tới nó. Trên máy chủ chạy nhiều tuần, chỉ cần giữ nhầm 1 KB mỗi request là đủ làm sập tiến trình.

## Bốn con số

| Tên | Là gì |
|---|---|
| `heapUsed` | Object JavaScript đang chiếm, gồm cả rác chưa dọn |
| `heapTotal` | Vùng heap V8 đã xin |
| `external`, `arrayBuffers` | Dữ liệu ngoài heap, như `Buffer` |
| `rss` | Toàn bộ bộ nhớ tiến trình giữ của hệ điều hành |

## V8 dọn theo thế hệ

Phần lớn object chết rất sớm. V8 chia heap thành:

- **vùng trẻ**, nhỏ, dọn thường xuyên và nhanh (Scavenge);
- **vùng già**, chứa object sống sót qua vài lần dọn, dọn ít hơn và tốn hơn (Mark-Compact).

Vì vậy `heapUsed` lên xuống hình răng cưa là bình thường. Dấu hiệu rò rỉ là **đáy** của răng cưa cứ cao dần.

# Ví dụ

## Ví dụ mẫu (I Do)

### Dọn nhiều lần, rất nhẹ

`generations.sh` tạo 20 triệu object tạm và đếm số lần dọn bằng cờ `--trace-gc`:

```bash
node --trace-gc samples/garbage.mjs | awk '
    /Scavenge/ {young++} /Mark-Compact/ {old++}
    END {print "many young collections:", (young > 20); print "few old ones:", (old < young / 5)}'
```

```
many young collections: 1
few old ones: 1
```

### `Buffer` nằm ngoài heap

```javascript
const MB = 1024 * 1024;
const before = process.memoryUsage();
const buffers = Array.from({ length: 20 }, () => Buffer.alloc(5 * MB, 1));
const after = process.memoryUsage();
const grew = (key) => Math.round((after[key] - before[key]) / MB);

console.log('buffers:', buffers.length * 5, 'MB');
console.log('heapUsed grew by about', grew('heapUsed'), 'MB');
console.log('arrayBuffers grew by about', grew('arrayBuffers'), 'MB');
console.log('rss grew by more than 90 MB:', grew('rss') > 90);
```

```
buffers: 100 MB
heapUsed grew by about -0 MB
arrayBuffers grew by about 100 MB
rss grew by more than 90 MB: true
```

100 MB dữ liệu mà `heapUsed` không đổi. Chỉ theo dõi `heapUsed` thì bỏ sót loại rò rỉ này; phải nhìn cả `rss`.

### So hai snapshot

**Heap snapshot** là danh sách mọi object đang sống. Một snapshot thì có quá nhiều thứ để đọc. So hai cái, trước và sau khi lặp lại một việc, thì thứ tăng lên lộ ra.

`snapshot.mjs`:

```javascript
/** Count live objects by class name in a V8 heap snapshot. */
import { getHeapSnapshot } from 'node:v8';
import { json } from 'node:stream/consumers';

export async function countObjects() {
  const { snapshot, nodes, strings } = await json(getHeapSnapshot());
  const fields = snapshot.meta.node_fields;
  const types = snapshot.meta.node_types[0];
  const [type, name, size] = ['type', 'name', 'self_size'].map((field) => fields.indexOf(field));
  const counts = new Map();
  for (let i = 0; i < nodes.length; i += fields.length) {
    if (types[nodes[i + type]] !== 'object') continue;
    const key = strings[nodes[i + name]];
    const entry = counts.get(key) ?? { count: 0, bytes: 0 };
    entry.count += 1;
    entry.bytes += nodes[i + size];
    counts.set(key, entry);
  }
  return counts;
}

/** The classes whose number of live objects grew the most. */
export function growth(before, after, limit = 3) {
  return [...after]
    .map(([name, { count }]) => ({ name, grew: count - (before.get(name)?.count ?? 0) }))
    .sort((a, b) => b.grew - a.grew)
    .slice(0, limit);
}
```

`demo.mjs` xử lý 1000 request, mỗi request tạo một `Session` (lớp này nằm ở `samples/objects.mjs`):

```javascript
import { Session } from './samples/objects.mjs';
import { countObjects, growth } from './snapshot.mjs';

const sessions = new Map();
function handleRequest(id) {
  const session = new Session(id);
  sessions.set(id, session);
  return session.id;
}

handleRequest(0);
const before = await countObjects();
for (let id = 1; id <= 1000; id++) handleRequest(id);
const after = await countObjects();

console.log(growth(before, after, 2));
sessions.clear();
console.log('after clear:', (await countObjects()).get('Session')?.count ?? 0);
```

```
[ { name: 'Array', grew: 1003 }, { name: 'Session', grew: 1000 } ]
after clear: 0
```

1000 request, thêm đúng 1000 `Session` còn sống, kèm 1000 mảng `history` của chúng. Xóa `Map` thì về 0, vậy `Map` là thứ đang giữ.

V8 tự dọn rác trước khi chụp, nên thứ còn trong snapshot là thứ **thật sự** còn bị giữ. Trong thực tế, dùng tab Memory của Chrome DevTools với `node --inspect`: chụp hai lần, chọn "Comparison", rồi xem mục "Retainers" để biết ai giữ. Chụp trên máy thật cần
cẩn thận: tiến trình dừng lại trong lúc chụp, và file chứa cả dữ liệu của khách.

## Cùng làm (We Do): timer giữ object

```javascript
function leaky() {
  const session = new Session(1);
  setInterval(() => session.history.length, 60_000);
}
```

Biến `session` là biến cục bộ, hàm đã kết thúc. Điền chỗ trống:

- Đường giữ object: timer đang chạy → hàm callback → ____ → `session`.
- Sửa: giữ lại giá trị `setInterval` trả về và gọi ____ khi xong.

Gợi ý: nhớ lại bài closure. Callback cần `session`, vậy nó mang theo thứ gì?

Đáp án: closure (vùng biến của `leaky`); `clearInterval`. `closure_leak.mjs` đếm lại:

```javascript
import { Session } from './samples/objects.mjs';
import { countObjects } from './snapshot.mjs';

const live = async () => (await countObjects()).get('Session')?.count ?? 0;

function leaky() {
  const session = new Session(1);
  const timer = setInterval(() => session.history.length, 60_000);
  timer.unref();
}
for (let i = 0; i < 100; i++) leaky();
console.log('timer keeps them alive:', await live());

function clean() {
  const session = new Session(2);
  const timer = setInterval(() => session.history.length, 60_000);
  clearInterval(timer);
}
for (let i = 0; i < 100; i++) clean();
console.log('after 100 clean ones, still:', await live());
```

```
timer keeps them alive: 100
after 100 clean ones, still: 100
```

100 cái từ `leaky` ở lại mãi. 100 cái từ `clean` không để lại gì.

## Tự làm (You Do)

1. `TtlCache`: giới hạn số mục và thời gian sống. Cho phép truyền đồng hồ vào để test không phải chờ.
2. Bạn thấy `rss` tăng còn `heapUsed` đứng yên. Nêu hai nghi phạm.
3. Chạy một server của bạn với `--inspect`, chụp snapshot, gửi 200 request, chụp lại. Loại nào tăng khoảng 200?

Lời giải bài 1 (`youDo.mjs`, kiểm tra bằng `memory.test.mjs`):

```javascript
/** Exercise 1: a cache that is limited in time and in size. */
export class TtlCache {
  #items = new Map();
  #ttlMs;
  #max;
  #clock;

  constructor({ ttlMs, max, clock = Date.now }) {
    this.#ttlMs = ttlMs;
    this.#max = max;
    this.#clock = clock;
  }

  get(key) {
    const item = this.#items.get(key);
    if (!item) return undefined;
    if (this.#clock() >= item.expires) {
      this.#items.delete(key);
      return undefined;
    }
    return item.value;
  }

  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, { value, expires: this.#clock() + this.#ttlMs });
    if (this.#items.size > this.#max) this.#items.delete(this.#items.keys().next().value);
  }

  get size() {
    return this.#items.size;
  }
}
```

Lời giải bài 2: `Buffer` bị giữ lại, hoặc thư viện viết bằng C++. Bộ nhớ bị phân mảnh cũng làm `rss` cao hơn mức đang dùng.

# Lỗi hay gặp

## 1. Thấy bộ nhớ tăng là kết luận rò rỉ

`samples/release.mjs` tạo hai triệu object rồi bỏ đi (`misconception_rss.sh`):

```
heap grew: true | came back after release: true
```

Vì sao: V8 chỉ dọn khi cần, nên bộ nhớ cao ở một thời điểm chưa nói lên gì.

Sửa: lặp lại cùng một việc nhiều vòng, đo sau mỗi vòng, và xem đáy có tăng đều không. Bài 027 làm đúng cách này.

## 2. Tăng giới hạn heap để chữa rò rỉ

`broken_out_of_memory.sh` chạy `samples/keep_all.mjs`, một chương trình giữ mọi thứ, với giới hạn 40 MB:

```
FATAL ERROR: Reached heap limit Allocation failed - JavaScript heap out of memory
```

Tăng `--max-old-space-size` chỉ dời lúc sập từ 2 giờ chiều sang 5 giờ chiều.

Sửa: tìm thứ đang giữ. Chỉ tăng giới hạn khi chương trình thật sự cần nhiều dữ liệu cùng lúc.

## 3. Gọi `gc()` trong code thật

Dọn toàn bộ làm tiến trình dừng, mà không giải phóng được thứ đang bị giữ. `gc()` chỉ dùng trong phép đo.

# Tóm tắt

- `heapUsed` là object JavaScript; `Buffer` nằm ở `arrayBuffers`; `rss` là tất cả.
- Răng cưa là bình thường; đáy tăng dần mới là rò rỉ.
- So hai snapshot quanh một việc lặp lại để thấy loại object tăng.
- Tìm thứ đang giữ: `Map`, listener, timer, closure.
- Bộ nhớ đệm nào cũng cần giới hạn.

Bài tiếp theo: `026-security-dependencies`, code của người khác trong ứng dụng của bạn.
