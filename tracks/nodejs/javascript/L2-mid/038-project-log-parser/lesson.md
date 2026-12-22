---
title: "Mini-project: đọc log và báo cáo lỗi theo giờ"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/033-debugging-and-testing
  - tracks/nodejs/javascript/L2-mid/034-map-set
  - tracks/nodejs/javascript/L2-mid/035-iterators-generators
  - tracks/nodejs/javascript/L2-mid/036-regex
  - tracks/nodejs/javascript/L2-mid/037-date-intl
status: verified
scene3d: null
sources:
  - https://javascript.info/regexp-introduction
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia bài toán thành các hàm nhỏ: đọc một dòng, đi qua các dòng, tổng hợp, trình bày.
2. Ghép regex, generator, `Map`, `Set` và `Intl` trong một chương trình.
3. Xử lý dòng hỏng mà không dừng và không giấu.
4. Viết test cho từng hàm, gồm cả các trường hợp biên.

# Giải thích

Đây là dự án cuối của bậc L2. Nó dùng: regex (036), generator (035), `Map` và `Set` (034), test (033), ngày giờ (037).

Đầu vào là log của một cửa hàng, giờ ghi theo UTC:

```text
2026-03-01T01:20:11Z ERROR [payment] order 1024 timed out
```

Yêu cầu:

1. Đếm lỗi theo **giờ Việt Nam** và theo dịch vụ.
2. Liệt kê các **loại** lỗi; `order 1024 timed out` và `order 1031 timed out` là một loại.
3. Dòng không đúng dạng thì bỏ qua, nhưng phải cho biết đã bỏ bao nhiêu.

## Chia thành bốn hàm

```text
text ──> parseLines ──> summarise ──> render ──> chữ in ra
           │ parseLine     Map, Set
```

Chỉ `demo.mjs` đọc file và in. Bốn hàm kia nhận dữ liệu vào và trả dữ liệu ra, nên test chúng không cần file, và sau này đổi nơi đọc hay cách in cũng không phải sửa phần tính toán.

# Ví dụ

## Ví dụ mẫu (I Do): `logReport.mjs`

```javascript
// module: used by demo.mjs and the tests
const LINE = /^(?<time>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) (?<level>INFO|WARN|ERROR) \[(?<service>[\w-]+)\] (?<message>.+)$/;

export function parseLine(line) {
  const match = line.match(LINE);
  if (match === null) {
    return null;
  }
  const { time, level, service, message } = match.groups;
  const date = new Date(time);
  return Number.isNaN(date.getTime()) ? null : { date, level, service, message };
}

export function* parseLines(text) {
  for (const line of text.split('\n')) {
    if (line.trim() !== '') {
      yield parseLine(line);
    }
  }
}

const increase = (counts, key) => counts.set(key, (counts.get(key) ?? 0) + 1);

export function summarise(entries, timeZone = 'Asia/Ho_Chi_Minh') {
  const hour = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', hourCycle: 'h23', timeZone });
  const report = { total: 0, skipped: 0, errorsByHour: new Map(), errorsByService: new Map(), kinds: new Set() };

  for (const entry of entries) {
    if (entry === null) {
      report.skipped += 1;
      continue;
    }
    report.total += 1;
    if (entry.level === 'ERROR') {
      increase(report.errorsByHour, hour.format(entry.date));
      increase(report.errorsByService, entry.service);
      report.kinds.add(entry.message.replace(/\d+/g, '#'));
    }
  }
  return report;
}

export const sortByCount = (counts) => [...counts].sort(([a, x], [b, y]) => y - x || a.localeCompare(b));

export function render({ total, skipped, errorsByHour, errorsByService, kinds }) {
  const table = (counts) => counts.map(([key, count]) => `  ${key.padEnd(8)} ${'#'.repeat(count)} ${count}`);
  return [
    `${total} dòng hợp lệ, bỏ qua ${skipped}`,
    'Lỗi theo giờ (Việt Nam):',
    ...table([...errorsByHour].sort()),
    'Lỗi theo dịch vụ:',
    ...table(sortByCount(errorsByService)),
    `Loại lỗi: ${[...kinds].join('; ')}`,
  ].join('\n');
}
```

Lý do của từng quyết định:

- `parseLine` trả về `null` cho dòng hỏng thay vì ném lỗi: dòng hỏng là chuyện **bình thường** trong log thật. `summarise` là nơi duy nhất đếm.
- Regex chỉ kiểm tra **hình dạng**. `2026-13-45T99:00:00Z` đúng dạng nhưng không phải ngày thật, nên cần thêm bước kiểm tra `Invalid Date`.
- Giờ lấy qua `Intl.DateTimeFormat` có `timeZone`. Tạo bộ định dạng **một lần** ngoài vòng lặp, vì tạo nó khá tốn.
- `replace(/\d+/g, '#')` biến hai thông điệp chỉ khác số thành cùng một chuỗi, rồi `Set` bỏ trùng.
- `y - x || a.localeCompare(b)`: số lượng bằng nhau thì xếp theo tên, để kết quả luôn cố định.

File mẫu (`sample.log`) có một dòng lạ, một dòng trống và một dòng ngày sai. Chạy `demo.mjs`:

```javascript
import { readFileSync } from 'node:fs';
import { parseLines, render, summarise } from './logReport.mjs';

const text = readFileSync(new URL('./sample.log', import.meta.url), 'utf8');
console.log(render(summarise(parseLines(text))));
```

```
6 dòng hợp lệ, bỏ qua 2
Lỗi theo giờ (Việt Nam):
  00       # 1
  08       ## 2
  09       # 1
Lỗi theo dịch vụ:
  payment  ### 3
  mail-out # 1
Loại lỗi: order # timed out; cannot reach #.#.#.#; card rejected
```

Lỗi lúc 17:30 UTC được tính vào **00** giờ, tức sang ngày hôm sau ở Việt Nam. `new URL('./sample.log', import.meta.url)` tìm file cạnh module, dù bạn đang đứng ở thư mục nào.

## Cùng làm (We Do): thêm mức cảnh báo

Muốn đếm thêm số dòng theo từng mức (`INFO`, `WARN`, `ERROR`):

```js
const report = { ..., byLevel: ____ };
...
report.total += 1;
increase(report.____, ____);
```

1. Phải sửa `parseLine` không? ____
2. Test nào phải thêm? ____

Gợi ý: mức đã có trong kết quả của `parseLine` chưa?

Đáp án: `new Map()`, `byLevel`, `entry.level`. Không phải sửa `parseLine`. Thêm một test cho `summarise` có đủ ba mức, và một dòng trong `render`.

## Tự làm (You Do)

1. Viết test cho `parseLine` và `summarise` **trước khi** xem lời giải dưới đây. Nghĩ tới: dòng trống, thông điệp có ngoặc vuông, đúng ranh giới giữa hai giờ.
2. Thêm tùy chọn chỉ xét log từ một thời điểm trở đi: `summarise(entries, { since })`.
3. Đọc file vài GB mà không nạp hết vào bộ nhớ. Hàm nào phải đổi? (`nodejs/core` dạy cách đọc từng dòng.)

Lời giải bài 1:

```javascript
import assert from 'node:assert/strict';
import { describe, test } from 'node:test';
import { parseLine, parseLines, render, sortByCount, summarise } from './logReport.mjs';

const line = (time, level, service, message) => `2026-03-01T${time}Z ${level} [${service}] ${message}`;

describe('parseLine', () => {
  test('reads every part', () => {
    assert.deepEqual(parseLine(line('01:05:00', 'ERROR', 'mail-out', 'cannot [send]')), {
      date: new Date('2026-03-01T01:05:00Z'),
      level: 'ERROR',
      service: 'mail-out',
      message: 'cannot [send]',
    });
  });

  test('returns null for anything else', () => {
    for (const bad of ['', 'hello', line('01:05:00', 'DEBUG', 'web', 'x'), '2026-13-45T99:00:00Z ERROR [web] x']) {
      assert.equal(parseLine(bad), null, bad);
    }
  });
});

describe('summarise', () => {
  test('counts errors by local hour and by service', () => {
    const text = [
      line('01:59:59', 'ERROR', 'pay', 'order 1 failed'),
      line('02:00:00', 'ERROR', 'pay', 'order 22 failed'),
      line('17:30:00', 'ERROR', 'web', 'down'),
      line('03:00:00', 'INFO', 'web', 'fine'),
      '',
      'garbage',
    ].join('\n');
    const report = summarise(parseLines(text));
    assert.deepEqual([report.total, report.skipped], [4, 1]);
    assert.deepEqual([...report.errorsByHour], [['08', 1], ['09', 1], ['00', 1]]);
    assert.deepEqual([...report.errorsByService], [['pay', 2], ['web', 1]]);
    assert.deepEqual([...report.kinds], ['order # failed', 'down']);
  });

  test('an empty log', () => {
    const report = summarise(parseLines(''));
    assert.equal(report.total, 0);
    assert.match(render(report), /^0 dòng hợp lệ, bỏ qua 0/);
  });
});

test('sortByCount puts the largest first, ties by name', () => {
  assert.deepEqual(sortByCount(new Map([['b', 1], ['a', 1], ['c', 5]])), [['c', 5], ['a', 1], ['b', 1]]);
});
```

`01:59:59` và `02:00:00` nằm ở hai giờ khác nhau: test ranh giới bắt được lỗi làm tròn. Bài 3: chỉ `parseLines` phải đổi thành `async function*`, và `summarise` dùng `for await`.

# Lỗi hay gặp

```javascript
const time = '2026-03-01T17:30:00Z';
const hourInVietnam = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', timeZone: 'Asia/Ho_Chi_Minh' });
console.log('hour cut from the text:', time.slice(11, 13), '| hour in Vietnam:', hourInVietnam.format(new Date(time)));

const messages = ['order 1024 timed out', 'order 1031 timed out'];
console.log('kinds without a pattern:', new Set(messages).size);
console.log('kinds with a pattern:   ', new Set(messages.map((text) => text.replace(/\d+/g, '#'))).size);

console.log('sort() without a function:', [9, 10].sort());
```

Kết quả của `misconceptions.mjs`:

```
hour cut from the text: 17 | hour in Vietnam: 00
kinds without a pattern: 2
kinds with a pattern:    1
sort() without a function: [ 10, 9 ]
```

1. **Cắt giờ từ chuỗi.** Được giờ UTC, lệch 7 tiếng so với giờ người trực nhìn thấy.
2. **Gom loại lỗi bằng thông điệp nguyên văn.** Mỗi mã đơn thành một loại. Thay phần thay đổi bằng ký hiệu chung.
3. **`sort()` không có hàm so sánh.** Nó so như chuỗi, nên `10` đứng trước `9`.
4. **Viết một hàm lớn vừa đọc file, vừa tính, vừa in.** Muốn test phải tạo file và bắt chữ in ra. Tách ra thì test chỉ là so hai giá trị.

# Tóm tắt

- Tách phần đọc và in ra ngoài; phần tính toán chỉ nhận và trả dữ liệu.
- Regex kiểm tra dạng, rồi kiểm tra tiếp ý nghĩa.
- `Map` để đếm, `Set` để gom loại.
- Đếm số dòng bị bỏ qua và báo ra.
- Test cả ranh giới, không chỉ trường hợp đẹp.

Bài tiếp theo: `039-typescript-basics` (bậc L3), thêm kiểu để bắt lỗi trước khi chạy.
