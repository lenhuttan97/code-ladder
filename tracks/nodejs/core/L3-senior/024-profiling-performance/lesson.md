---
title: "Đo hiệu năng: tìm điểm nghẽn thay vì đoán"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L3-senior/022-event-loop-libuv
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/getting-started/profiling
  - https://nodejs.org/api/cli.html#--cpu-prof
  - https://nodejs.org/api/perf_hooks.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tạo CPU profile bằng `--cpu-prof` và chỉ ra hàm tốn thời gian nhất.
2. Phân biệt chậm do tính toán với chậm do chờ.
3. Viết phép đo so sánh đáng tin: nhiều lần, có khởi động, có trung vị.
4. Đọc p95, p99 và nói vì sao trung bình gây hiểu lầm.

# Giải thích

Đoán chỗ chậm thường sai. Quy trình đáng tin:

1. **Đo** để có con số gốc.
2. **Tìm** chỗ tốn nhất bằng profiler.
3. **Sửa một** thứ.
4. **Đo lại**, giữ thay đổi nếu con số tốt hơn.

## CPU hay chờ?

| Triệu chứng | Nguyên nhân | Công cụ |
|---|---|---|
| CPU gần 100%, độ trễ event loop cao | Tính toán đồng bộ | CPU profile |
| CPU thấp mà request vẫn lâu | Chờ database, mạng, hoặc thread pool | `performance.measure`, trace |

Tối ưu vòng lặp khi vấn đề là một truy vấn 800 ms thì không ai nhận ra khác biệt.

## Profiler lấy mẫu

CPU profiler hỏi hàng nghìn lần mỗi giây: "đang chạy hàm nào?". Hàm xuất hiện trong nhiều mẫu là hàm tốn thời gian. **Self time** là thời gian của chính hàm đó, **total time** tính cả các hàm nó gọi.

# Ví dụ

`report.mjs` ghép tên khách vào từng đơn, bản chậm và bản nhanh:

```javascript
/** Slow on purpose: for every order it searches the whole customer list. */
export function buildReport(orders, customers) {
  return orders.map((order) => {
    const customer = findCustomer(customers, order.customerId);
    return `${customer.name}: ${order.total}`;
  });
}

function findCustomer(customers, id) {
  return customers.find((customer) => customer.id === id);
}

/** Same result, one lookup per order. */
export function buildReportFast(orders, customers) {
  const byId = new Map(customers.map((customer) => [customer.id, customer]));
  return orders.map((order) => `${byId.get(order.customerId).name}: ${order.total}`);
}

export function sample(orderCount, customerCount) {
  const customers = Array.from({ length: customerCount }, (_, id) => ({ id, name: `C${id}` }));
  const orders = Array.from({ length: orderCount }, (_, i) => ({ customerId: (i * 7919) % customerCount, total: i }));
  return { orders, customers };
}
```

## Ví dụ mẫu (I Do)

### Bước 1: tạo và đọc profile

```bash
node --cpu-prof samples/slow_app.mjs      # writes CPU....cpuprofile
```

Mở file đó bằng tab Performance của Chrome DevTools, hoặc VS Code. File là JSON nên ta cũng tự đọc được (`top_functions.mjs`):

```javascript
/** Print the functions with the most own time from a .cpuprofile file. */
import { readFileSync } from 'node:fs';

export function topFunctions(profile, count = 3) {
  const own = new Map();
  const names = new Map(profile.nodes.map((node) => [node.id, node.callFrame.functionName || '(anonymous)']));
  profile.samples.forEach((id, i) => {
    own.set(names.get(id), (own.get(names.get(id)) ?? 0) + profile.timeDeltas[i]);
  });
  const total = profile.timeDeltas.reduce((sum, t) => sum + t, 0);
  return [...own]
    .sort((a, b) => b[1] - a[1])
    .slice(0, count)
    .map(([name, time]) => ({ name, percent: Math.round((time / total) * 100) }));
}

if (process.argv[2]) console.table(topFunctions(JSON.parse(readFileSync(process.argv[2], 'utf8')), 4));
```

`profile.sh` tạo profile rồi hỏi xem code tìm kiếm có đứng đầu không:

```
search code is on top: true
```

Tên hiện ra có thể là `find`, `findCustomer` hoặc `(anonymous)`, tùy V8 đã gộp hàm nào vào hàm nào. Vì vậy hãy nhìn cả hàm gọi nó.

### Bước 2: hiểu vì sao

`find` duyệt danh sách khách cho **mỗi** đơn: số đơn nhân số khách. Bản nhanh dựng `Map` một lần rồi tra. `measure_report.mjs` đo hai bản khi dữ liệu tăng gấp đôi:

```javascript
import { buildReport, buildReportFast, sample } from './report.mjs';

function median(fn, runs = 9) {
  const times = [];
  for (let i = 0; i < runs; i++) {
    const start = performance.now();
    fn();
    times.push(performance.now() - start);
  }
  return times.sort((a, b) => a - b)[Math.floor(runs / 2)];
}

for (const size of [500, 1000, 2000, 4000]) {
  const { orders, customers } = sample(size, size);
  const slow = median(() => buildReport(orders, customers));
  const fast = median(() => buildReportFast(orders, customers));
  console.log(`${size} orders: slow ${slow.toFixed(2)} ms, fast ${fast.toFixed(2)} ms`);
}
```

```
500 orders: slow 0.53 ms, fast 0.08 ms
1000 orders: slow 0.31 ms, fast 0.07 ms
2000 orders: slow 1.30 ms, fast 0.20 ms
4000 orders: slow 4.68 ms, fast 0.41 ms
```

Từ 2000 lên 4000 đơn, bản chậm tăng khoảng bốn lần, bản nhanh khoảng hai lần. Tốc độ **tăng** quan trọng hơn con số ở một kích thước.

### Bước 3: đo những đoạn chờ

CPU profile không thấy thời gian chờ. `measure_mark.mjs` bọc từng bước bằng `performance.measure`:

```javascript
import { performance, PerformanceObserver } from 'node:perf_hooks';
import { setTimeout as sleep } from 'node:timers/promises';

const seen = [];
new PerformanceObserver((list) => seen.push(...list.getEntries())).observe({ type: 'measure' });

async function step(name, work) {
  const start = performance.now();
  try {
    return await work();
  } finally {
    performance.measure(name, { start });
  }
}

await step('load orders', () => sleep(40));
await step('render', () => sleep(10));
await sleep(5);
for (const { name, duration } of seen) console.log(`${name}: ${duration.toFixed(0)} ms`);
```

```
load orders: 40 ms
render: 10 ms
```

`finally` bảo đảm bước bị lỗi cũng được ghi lại.

## Cùng làm (We Do): phân vị

100 request: 95 cái mất 20 ms, 5 cái mất 900 ms. Điền chỗ trống:

```javascript
export function percentile(values, p) {
  const sorted = [...values].____((a, b) => a - b);
  return sorted[Math.max(0, Math.____((p / 100) * sorted.length) - 1)];
}
```

Gợi ý: p95 là giá trị mà 95% số đo **không vượt quá**. Vị trí đó tính ra lẻ thì làm tròn về phía nào?

Đáp án (`percentile.mjs`):

```javascript
export function percentile(values, p) {
  const sorted = [...values].sort((a, b) => a - b);
  return sorted[Math.max(0, Math.ceil((p / 100) * sorted.length) - 1)];
}

const times = [...Array(95).fill(20), ...Array(5).fill(900)];
const mean = times.reduce((sum, t) => sum + t, 0) / times.length;
console.log({ mean, p50: percentile(times, 50), p95: percentile(times, 95), p99: percentile(times, 99) });
```

```
{ mean: 64, p50: 20, p95: 20, p99: 900 }
```

Trung bình 64 ms mô tả một request không hề tồn tại. p99 cho thấy có người phải chờ 900 ms. Một trang gọi 20 API thì khả năng gặp ít nhất một cái chậm là rất cao.

## Tự làm (You Do)

1. Chạy `node --cpu-prof` trên một script của bạn. Ghi ba hàm đứng đầu theo self time.
2. Sửa `buildReport` để chịu được đơn có `customerId` không tồn tại, ở cả hai bản. Viết test giữ hai bản cho cùng kết quả.
3. Request mất 1,2 giây, CPU chỉ 5%. Kể ba thứ bạn sẽ đo.

Lời giải bài 3: thời gian từng truy vấn, thời gian gọi dịch vụ ngoài, thời gian chờ kết nối từ pool. Các bước chạy lần lượt mà lẽ ra chạy cùng lúc cũng là thủ phạm quen thuộc.

`perf.test.mjs` có test mẫu cho bài 2: bản nhanh phải cho đúng kết quả của bản chậm.

# Lỗi hay gặp

## 1. Đo một lần duy nhất

`measure_warmup.mjs` đo cùng một hàm ở lần gọi đầu và sau hai nghìn lần:

```
first call 357 µs, after warm-up 21 µs
```

Vì sao: V8 biên dịch tối ưu các hàm chạy nhiều. Lần đầu luôn chậm hơn.

Sửa: chạy khởi động, đo nhiều lần, lấy trung vị.

## 2. Đo code không ai dùng kết quả

V8 có thể bỏ hẳn phép tính mà kết quả không được dùng, và bạn đo được số 0 rất đẹp.

Sửa: dùng kết quả, như cộng dồn rồi in ra. Tốt hơn nữa: đo cả chức năng thật với dữ liệu cỡ thật.

## 3. Đo trên máy cá nhân với 10 hàng

Với 10 khách, `find` nhanh hơn dựng `Map`. Vấn đề chỉ lộ khi dữ liệu lớn.

Sửa: đo ở vài kích thước, trong đó có kích thước của năm sau.

## 4. Tối ưu thứ chiếm 2%

Hàm chiếm 2% thời gian mà nhanh gấp đôi thì tổng chỉ bớt 1%.

Sửa: bắt đầu từ hàm đứng đầu profile.

# Tóm tắt

- Đo, tìm, sửa một thứ, đo lại.
- `--cpu-prof` cho việc tính toán; `performance.measure` cho việc chờ.
- Đo nhiều lần, có khởi động, lấy trung vị, ở nhiều kích thước.
- Nhìn p95 và p99, không chỉ trung bình.
- Chữa hàm tốn nhất trước.

Bài tiếp theo: `025-memory-gc`, khi thứ tăng mãi là bộ nhớ.
