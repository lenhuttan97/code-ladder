---
title: "Back-pressure: đừng ghi nhanh hơn nơi nhận"
track: nodejs/core
level: L3
prereqs:
  - tracks/nodejs/core/L1-junior/009-streams
  - tracks/nodejs/core/L3-senior/022-event-loop-libuv
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/modules/backpressuring-in-streams
  - https://nodejs.org/api/stream.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích ý nghĩa của giá trị mà `write()` trả về và sự kiện `drain`.
2. Đo lượng dữ liệu dồn lại khi bỏ qua tín hiệu đó.
3. Nối stream bằng `pipeline` để vừa giữ nhịp vừa dọn dẹp khi có lỗi.
4. Viết `Transform` xử lý đúng khi dữ liệu bị cắt giữa chừng.

# Giải thích

Bài 009 dùng stream để đọc file lớn mà không nạp hết vào bộ nhớ. Lợi ích đó mất ngay nếu nơi đọc nhanh hơn nơi ghi: đĩa đọc 500 MB mỗi giây, mạng của khách chỉ nhận 2 MB. Phần chênh lệch dồn ở đâu? Trong bộ nhớ của bạn.

## Tín hiệu "chậm lại"

Mỗi stream ghi có một bộ đệm. `highWaterMark` là mức coi như đầy, thường 64 KiB.

- `write(chunk)` luôn nhận dữ liệu, kể cả khi đã quá mức. Nó trả `false` để **xin** bạn dừng.
- Khi bộ đệm vơi hết, stream phát sự kiện `drain`: ghi tiếp được rồi.

Tín hiệu đi ngược từ nơi nhận về nơi gửi này gọi là **back-pressure**.

`highWaterMark` không phải giới hạn cứng. Bỏ qua `false` thì bộ đệm cứ lớn, tới khi hết bộ nhớ.

## `pipeline` lo giúp

`pipeline(a, b, c)` tự dừng `a` khi `b` hoặc `c` đầy, và khi một stream lỗi thì đóng tất cả.

# Ví dụ

`slow_writer.mjs` là một nơi nhận chậm, ghi nhớ hàng chờ dài nhất:

```javascript
import { Writable } from 'node:stream';
import { setTimeout as sleep } from 'node:timers/promises';

/** A destination that needs `ms` for every chunk and remembers the longest queue it had. */
export function slowWriter(ms, options = {}) {
  const writer = new Writable({
    ...options,
    async write(chunk, encoding, done) {
      writer.longestQueue = Math.max(writer.longestQueue, writer.writableLength);
      await sleep(ms);
      writer.received += chunk.length;
      done();
    },
  });
  writer.longestQueue = 0;
  writer.received = 0;
  return writer;
}
```

## Ví dụ mẫu (I Do)

### Bỏ qua và tôn trọng tín hiệu

`demo.mjs` ghi 50 khúc, mỗi khúc 16 KiB:

```javascript
import { once } from 'node:events';

import { slowWriter } from './slow_writer.mjs';

const chunk = Buffer.alloc(16 * 1024);

const flooded = slowWriter(1);
const answers = [];
for (let i = 0; i < 50; i++) answers.push(flooded.write(chunk));
flooded.end();
await once(flooded, 'finish');
console.log('write() said stop from chunk', answers.indexOf(false) + 1);
console.log('ignored it, longest queue:', flooded.longestQueue / 1024, 'KiB');

const polite = slowWriter(1);
for (let i = 0; i < 50; i++) {
  if (!polite.write(chunk)) await once(polite, 'drain');
}
polite.end();
await once(polite, 'finish');
console.log('waited for drain, longest queue:', polite.longestQueue / 1024, 'KiB');
console.log('same data:', flooded.received === polite.received);
```

```
write() said stop from chunk 4
ignored it, longest queue: 784 KiB
waited for drain, longest queue: 48 KiB
same data: true
```

Tới khúc thứ 4, tức 64 KiB, `write` xin dừng. Bỏ qua thì gần như toàn bộ dữ liệu nằm trong bộ nhớ. Chờ `drain` thì hàng chờ không quá 64 KiB, và dữ liệu nhận được vẫn đủ. File 5 GB thì khác biệt là 5 GB so với 64 KiB.

### Dùng `pipeline`

`pipeline.mjs` sinh 1000 hàng, đổi sang CSV, rồi ghi ra nơi chậm:

```javascript
import { Readable, Transform } from 'node:stream';
import { pipeline } from 'node:stream/promises';

import { slowWriter } from './slow_writer.mjs';

let produced = 0;
function* rows() {
  for (let i = 1; i <= 1000; i++) {
    produced = i;
    yield { id: i, note: 'x'.repeat(1000) };
  }
}

const toCsv = new Transform({
  writableObjectMode: true,
  transform(row, encoding, done) {
    done(null, `${row.id},${row.note}\n`);
  },
});

const target = slowWriter(1);
setTimeout(() => console.log('after 100 ms, rows produced < 500:', produced < 500), 100);
await pipeline(Readable.from(rows()), toCsv, target);
console.log('all rows:', produced, '| longest queue under 70 KiB:', target.longestQueue < 70 * 1024);
```

```
after 100 ms, rows produced < 500: true
all rows: 1000 | longest queue under 70 KiB: true
```

Generator chỉ được gọi khi phía sau còn chỗ. Sau 100 ms, nó mới sinh ra một phần các hàng, dù có thể sinh hết ngay.

## Cùng làm (We Do): tách dòng

Dữ liệu tới theo khúc, không theo dòng. Một dòng, thậm chí một chữ có dấu, có thể bị cắt làm đôi. Điền chỗ trống:

```javascript
transform(chunk, encoding, done) {
  const lines = (rest + decoder.decode(chunk, { ____: true })).split('\n');
  rest = lines.____();
  for (const line of lines) this.push(line);
  done();
},
flush(done) {
  rest += decoder.decode();
  if (____) this.push(rest);
  done();
},
```

Gợi ý: sau khi `split`, phần tử cuối đã chắc là một dòng trọn vẹn chưa? File không có dấu xuống dòng ở cuối thì sao?

Đáp án (`we_do.mjs`), thử bằng cách đưa vào **từng byte** một:

```javascript
import { Transform } from 'node:stream';

/** Split a byte stream into lines, even when a line or a character is cut between two chunks. */
export function splitLines() {
  const decoder = new TextDecoder();
  let rest = '';
  return new Transform({
    readableObjectMode: true,
    transform(chunk, encoding, done) {
      const lines = (rest + decoder.decode(chunk, { stream: true })).split('\n');
      rest = lines.pop();
      for (const line of lines) this.push(line);
      done();
    },
    flush(done) {
      rest += decoder.decode();
      if (rest) this.push(rest);
      done();
    },
  });
}

const bytes = Buffer.from('xin chào\nđơn hàng\ncuối');
const splitter = splitLines();
for (const byte of bytes) splitter.write(Buffer.from([byte]));
splitter.end();
console.log(await splitter.toArray());
```

```
[ 'xin chào', 'đơn hàng', 'cuối' ]
```

`TextDecoder` với `stream: true` giữ lại các byte dở của chữ `đ`. Gọi thẳng `chunk.toString()` thì chữ đó thành ký tự lỗi.

## Tự làm (You Do)

1. `limitBytes(limit)`: cho qua tối đa `limit` byte, quá thì báo lỗi. Dùng khi nhận file tải lên.
2. `forEachItem(source, handle)`: xử lý từng phần tử bằng hàm `async`, không đọc trước quá nhiều.
3. Đoạn sau bỏ qua back-pressure ở đâu? `source.on('data', async (row) => { await save(row); })`

Lời giải bài 1 và 2 (`youDo.mjs`, kiểm tra bằng `stream.test.mjs`):

```javascript
import { Transform } from 'node:stream';

/** Exercise 1: let at most `limit` bytes through, then fail. */
export function limitBytes(limit) {
  let seen = 0;
  return new Transform({
    transform(chunk, encoding, done) {
      seen += chunk.length;
      if (seen > limit) done(new Error(`more than ${limit} bytes`));
      else done(null, chunk);
    },
  });
}

/** Exercise 2: process a stream with an async function, one item at a time. */
export async function forEachItem(source, handle) {
  let count = 0;
  for await (const item of source) {
    await handle(item);
    count++;
  }
  return count;
}
```

Lời giải bài 3: `on('data')` không chờ hàm `async`. Mọi hàng được đọc ngay và hàng nghìn lệnh `save` chạy cùng lúc. Dùng `for await` như bài 2.

# Lỗi hay gặp

## 1. Dùng `.pipe()` rồi quên xử lý lỗi

```javascript
import { PassThrough, Readable, Writable } from 'node:stream';
import { pipeline } from 'node:stream/promises';

const failing = () => new Readable({ read() { this.destroy(new Error('disk error')); } });

const source = failing();
const target = new PassThrough();
source.on('error', () => {});
source.pipe(target);
await new Promise((resolve) => setTimeout(resolve, 20));
console.log('pipe: target closed after the error?', target.destroyed);

const target2 = new Writable({ write(chunk, encoding, done) { done(); } });
await pipeline(failing(), target2).catch((error) => console.log('pipeline:', error.message));
console.log('pipeline: target closed after the error?', target2.destroyed);
```

```
pipe: target closed after the error? false
pipeline: disk error
pipeline: target closed after the error? true
```

Vì sao: `pipe` chuyển dữ liệu, không chuyển lỗi. Nơi nhận mở mãi: file không được đóng, request của khách treo.

Sửa: dùng `pipeline` từ `node:stream/promises`.

## 2. Tăng `highWaterMark` để hết chậm

Bộ đệm lớn hơn chỉ hoãn vấn đề, và nhân lên theo số kết nối: 1000 khách × 10 MB là 10 GB.

Sửa: tìm chỗ chậm nhất trong chuỗi. Chỉ tăng khi đo thấy có lợi.

## 3. Gom cả stream thành một chuỗi

`for await (const chunk of req) body += chunk` với file tải lên 2 GB là nạp cả file vào bộ nhớ, và làm hỏng chữ có dấu bị cắt đôi.

Sửa: chuyển thẳng bằng `pipeline`, kèm `limitBytes`.

# Tóm tắt

- `write()` trả `false` là xin dừng; `drain` là mời ghi tiếp.
- Bỏ qua tín hiệu thì dữ liệu dồn vào bộ nhớ.
- `pipeline` giữ nhịp và đóng mọi stream khi có lỗi; `pipe` thì không lo phần lỗi.
- Khúc dữ liệu có thể cắt ở bất kỳ byte nào.
- `for await` xử lý lần lượt và tự giữ nhịp.

Bài tiếp theo: `024-profiling-performance`, tìm đúng hàm làm chương trình chậm.
