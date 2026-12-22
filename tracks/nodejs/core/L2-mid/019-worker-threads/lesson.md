---
title: "Worker threads: đưa việc nặng ra khỏi luồng chính"
track: nodejs/core
level: L2
prereqs:
  - tracks/nodejs/core/L2-mid/018-child-processes
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/worker_threads.html
  - https://nodejs.org/docs/latest-v22.x/api/worker_threads.html
  - https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra việc nào cần worker thread, việc nào chỉ cần `async`.
2. Gửi việc và nhận kết quả bằng `postMessage`.
3. Giải thích dữ liệu được **sao chép**, **chuyển giao** hay **dùng chung** giữa các luồng.
4. Dùng một nhóm worker (pool) thay vì tạo worker mới cho mỗi việc.

# Giải thích

`nodejs/javascript#031` cho thấy một vòng lặp nặng làm đứng mọi thứ, và `async` không giúp được. Bài 018 dùng tiến trình con, nhưng khởi động chậm và mỗi cái một bộ nhớ riêng. **Worker thread** nằm ở giữa: một luồng JavaScript nữa, **trong cùng** tiến trình, có vòng lặp sự kiện của riêng nó.

| Việc | Dùng |
|---|---|
| chờ mạng, đọc file, hỏi cơ sở dữ liệu | `async/await`; worker không giúp gì |
| tính toán lâu bằng JavaScript (nén, xử lý ảnh, phân tích dữ liệu) | worker thread |
| chạy chương trình khác | tiến trình con |

Mốc thô: một đoạn tính toán giữ luồng chính quá vài chục mili giây trong server thì nên xem xét đưa ra worker.

## Luồng không dùng chung biến

Mỗi worker có biến riêng, khác với thread của Java. Chúng gửi tin nhắn cho nhau, và dữ liệu đi theo một trong ba cách:

- **Sao chép** (mặc định): an toàn, nhưng tốn thời gian với dữ liệu lớn.
- **Chuyển giao**: vùng nhớ đổi chủ, không sao chép; bên gửi mất quyền dùng.
- **Dùng chung** (`SharedArrayBuffer`): nhanh nhất, nhưng hai bên ghi cùng lúc thì hỏng nếu không dùng `Atomics`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đếm số nguyên tố

`prime_worker.mjs` nghe tin nhắn, tính, rồi trả lời:

```javascript
// module: the worker
import { parentPort } from 'node:worker_threads';

function countPrimes(limit) {
  let count = 0;
  for (let n = 2; n <= limit; n += 1) {
    let isPrime = true;
    for (let d = 2; d * d <= n; d += 1) {
      if (n % d === 0) {
        isPrime = false;
        break;
      }
    }
    count += isPrime ? 1 : 0;
  }
  return count;
}

parentPort.on('message', (limit) => {
  if (!Number.isInteger(limit)) {
    throw new TypeError(`limit must be a whole number, got ${limit}`);
  }
  parentPort.postMessage(countPrimes(limit));
});
```

`demo.mjs` gửi việc và vẫn rảnh tay:

```javascript
import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const worker = new Worker(new URL('./prime_worker.mjs', import.meta.url));

let ticks = 0;
const timer = setInterval(() => (ticks += 1), 5);

worker.postMessage(2_000_000);
const [count] = await once(worker, 'message');
clearInterval(timer);
await worker.terminate();

console.log('primes:', count);
console.log('the main thread stayed free:', ticks > 5);
```

```
primes: 148933
the main thread stayed free: true
```

Đồng hồ vẫn chạy đều trong lúc tính. Nếu gọi thẳng `countPrimes` trên luồng chính thì `ticks` là 0. `terminate()` tắt worker; quên nó thì chương trình không thoát, vì worker còn đang nghe.

### Ba cách đưa dữ liệu

```javascript
import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const echo = `
  const { parentPort } = require('node:worker_threads');
  parentPort.on('message', (value) => { value.touched = true; parentPort.postMessage(value); });
`;
const worker = new Worker(echo, { eval: true });

const original = { name: 'Lan', createdAt: new Date(0), tags: new Set(['a']) };
worker.postMessage(original);
const [copy] = await once(worker, 'message');
console.log('original changed:', 'touched' in original, '| copy:', copy);

try {
  worker.postMessage({ greet: () => 'hi' });
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}

const bytes = new Uint8Array(1024);
worker.postMessage({ bytes }, [bytes.buffer]);
console.log('after a transfer the sender has', bytes.byteLength, 'bytes');
await worker.terminate();
```

Kết quả của `copying.mjs`:

```
original changed: false | copy: {
  name: 'Lan',
  createdAt: 1970-01-01T00:00:00.000Z,
  tags: Set(1) { 'a' },
  touched: true
}
DataCloneError: () => 'hi' could not be cloned.
after a transfer the sender has 0 bytes
```

- Bản gốc không đổi: worker nhận một bản sao. `Date`, `Map`, `Set` sao chép được.
- Hàm thì không gửi được.
- Tham số thứ hai của `postMessage` là danh sách **chuyển giao**. Sau đó, mảng ở bên gửi có 0 byte.

### Dùng chung bộ nhớ

```javascript
import { once } from 'node:events';
import { Worker } from 'node:worker_threads';

const code = `
  const { workerData } = require('node:worker_threads');
  const counters = new Int32Array(workerData);
  for (let i = 0; i < 100000; i += 1) {
    counters[0] += 1;
    Atomics.add(counters, 1, 1);
  }
`;
const memory = new SharedArrayBuffer(8);
const workers = Array.from({ length: 4 }, () => new Worker(code, { eval: true, workerData: memory }));
await Promise.all(workers.map((worker) => once(worker, 'exit')));

const [plain, atomic] = new Int32Array(memory);
console.log('Atomics.add is exact:', atomic === 400000);
console.log('plain += can never exceed it:', plain <= 400000);
```

Kết quả của `shared.mjs`:

```
Atomics.add is exact: true
plain += can never exceed it: true
```

`counters[0] += 1` gồm ba bước: đọc, cộng, ghi. Hai luồng cùng đọc một giá trị thì mất một lần cộng, nên kết quả thường **nhỏ hơn** 400 000 và mỗi lần chạy một khác. `Atomics.add` làm cả ba bước liền một mạch.

### Nhóm worker

Tạo một worker mất vài chục mili giây. Dùng lại chúng thì tốt hơn (`pool.mjs`):

```javascript
// module: a small worker pool
import { Worker } from 'node:worker_threads';

export class WorkerPool {
  #file;
  #idle = [];
  #queue = [];
  #all = new Set();
  #closed = false;

  constructor(file, size) {
    this.#file = file;
    for (let i = 0; i < size; i += 1) {
      this.#addWorker();
    }
  }

  run(data) {
    if (this.#closed) {
      return Promise.reject(new Error('the pool is closed'));
    }
    return new Promise((resolve, reject) => {
      this.#queue.push({ data, resolve, reject });
      this.#next();
    });
  }

  async close() {
    this.#closed = true;
    await Promise.all([...this.#all].map((worker) => worker.terminate()));
  }

  #addWorker() {
    const worker = new Worker(this.#file);
    worker.on('message', (result) => {
      worker.job.resolve(result);
      worker.job = null;
      this.#idle.push(worker);
      this.#next();
    });
    worker.on('error', (error) => {
      worker.job?.reject(error);
      this.#all.delete(worker);
      this.#addWorker();
    });
    this.#all.add(worker);
    this.#idle.push(worker);
    this.#next();
  }

  #next() {
    if (this.#queue.length === 0 || this.#idle.length === 0) {
      return;
    }
    const worker = this.#idle.pop();
    worker.job = this.#queue.shift();
    worker.postMessage(worker.job.data);
  }
}
```

- Việc nhiều hơn worker thì xếp hàng.
- Worker ném lỗi không bắt thì nó **chết**. Nhóm báo lỗi cho đúng việc đó, rồi tạo worker khác thay thế.
- Kích thước hợp lý: gần bằng số lõi CPU, lấy bằng `os.availableParallelism()`. Nhiều hơn nữa thì các luồng chỉ tranh nhau.

## Cùng làm (We Do): chia một việc lớn

Đếm số nguyên tố tới 4 triệu bằng 4 worker. Chia đều thành bốn đoạn bằng nhau có tốt không?

```js
const ranges = [[1, 1_000_000], [1_000_001, 2_000_000], ...];
const counts = await Promise.all(ranges.map((range) => pool.____(range)));
const total = counts.____((sum, count) => sum + count, 0);
```

Gợi ý: kiểm tra một số lớn tốn nhiều bước hơn kiểm tra một số nhỏ. Worker nào xong sau cùng?

Đáp án: `run`, `reduce`. Chia đều chưa tốt, vì đoạn cuối nặng nhất và ba worker kia ngồi chờ. Chia thành **nhiều đoạn nhỏ**, ví dụ 40 đoạn, để ai xong thì lấy tiếp. (`prime_worker.mjs` phải sửa để nhận một khoảng.)

## Tự làm (You Do)

1. Đọc `pool.test.mjs` rồi tự viết lại `WorkerPool` mà không nhìn lời giải.
2. Thêm giới hạn thời gian: việc nào quá `ms` thì tắt worker đó và tạo cái mới. Vì sao không thể chỉ "hủy" một vòng lặp đang chạy?
3. Đo: tính bằng 1, 2, 4, 8 worker. Từ số nào thì không nhanh hơn nữa?

```javascript
import assert from 'node:assert/strict';
import { after, before, test } from 'node:test';
import { WorkerPool } from './pool.mjs';

let pool;
before(() => { pool = new WorkerPool(new URL('./prime_worker.mjs', import.meta.url), 2); });
after(() => pool.close());

test('runs more jobs than workers, results match their jobs', async () => {
  assert.deepEqual(await Promise.all([10, 100, 1000, 2, 1].map((limit) => pool.run(limit))), [4, 25, 168, 1, 0]);
});

test('a failing job rejects and the pool recovers', async () => {
  await assert.rejects(pool.run('abc'), /limit must be a whole number, got abc/);
  await assert.rejects(pool.run('def'), TypeError);
  await assert.rejects(pool.run('ghi'), TypeError);
  assert.equal(await pool.run(10), 4);
});

test('a closed pool refuses work', async () => {
  const closed = new WorkerPool(new URL('./prime_worker.mjs', import.meta.url), 1);
  await closed.close();
  await assert.rejects(closed.run(5), /closed/);
});
```

Bài 2: luồng đang bận tính toán không đọc tin nhắn, nên không nghe được lệnh hủy. Chỉ `terminate()` từ bên ngoài mới dừng được nó.

# Lỗi hay gặp

1. **Dùng worker để gọi API hay cơ sở dữ liệu.** Những việc đó đã không chặn luồng chính. Worker chỉ thêm chi phí.
2. **Tạo worker mới cho mỗi request.** Dùng nhóm.
3. **Quên nghe sự kiện `error`.** Worker chết, việc không bao giờ có kết quả, và request treo mãi.
4. **Gửi qua lại dữ liệu rất lớn.** Thời gian sao chép có thể lớn hơn thời gian tính. Chuyển giao `ArrayBuffer`, hoặc chỉ gửi đường dẫn file để worker tự đọc.
5. **Cộng dồn vào bộ nhớ dùng chung mà không có `Atomics`.** Sai lệch ngẫu nhiên, rất khó tái hiện.

# Tóm tắt

- Worker thread dành cho **tính toán**, không dành cho việc chờ.
- Dữ liệu mặc định được sao chép; mảng byte thì chuyển giao được.
- Bộ nhớ dùng chung cần `Atomics`.
- Dùng nhóm worker có kích thước gần bằng số lõi CPU, và thay worker đã chết.
- Chia việc thành nhiều phần nhỏ để các luồng bận đều nhau.

Bài tiếp theo: `020-cluster-pm2`, chạy nhiều bản của cả server.
