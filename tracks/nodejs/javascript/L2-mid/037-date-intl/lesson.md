---
title: "Ngày giờ, múi giờ và định dạng theo từng nước"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L1-junior/017-strings-numbers
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/blog/release/v26.0.0
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt một **thời điểm** với cách nó **hiển thị** ở một múi giờ.
2. Hiển thị ngày, tiền tệ và thứ tự chữ cái đúng kiểu Việt Nam bằng `Intl`.
3. Cộng trừ ngày mà không vướng lỗi tháng hay múi giờ.
4. Đọc được code dùng `Date` cũ, và biết `Temporal` thay đổi điều gì.

# Giải thích

Bài 017 làm việc với chuỗi và số. Ngày giờ trông giống chuỗi, nhưng có hai khái niệm dễ lẫn:

- **Thời điểm**: một khoảnh khắc duy nhất trên toàn thế giới. Cuộc họp bắt đầu, đơn hàng được đặt.
- **Ngày trên lịch**: sinh nhật, ngày lễ. Không gắn với múi giờ nào.

`Date` của JavaScript chỉ lưu **thời điểm**, dưới dạng số mili giây tính từ 1970-01-01 theo giờ UTC. Nó **không** lưu múi giờ. Múi giờ chỉ xuất hiện khi đọc vào hoặc in ra.

Quy tắc thực dụng: **lưu và truyền bằng UTC** (dạng ISO `2026-03-01T07:30:00.000Z`), chỉ đổi sang giờ địa phương lúc **hiển thị**.

## `Intl`: định dạng theo từng nước

Mỗi nơi viết ngày, số, tiền một kiểu. `Intl` có sẵn trong JavaScript và biết các quy tắc đó. Đừng tự ghép chuỗi `ngày + '/' + tháng`.

## `Temporal`

`Date` có nhiều cái bẫy, xem phần Lỗi hay gặp. `Temporal` là API mới tách rõ từng khái niệm: `Temporal.Instant` cho thời điểm, `Temporal.PlainDate` cho ngày trên lịch, `Temporal.ZonedDateTime` cho thời điểm kèm múi giờ. Theo roadmap của track, nó bật sẵn từ Node.js 26. Code trong bài chạy trên Node.js 22 nên dùng
`Date`; đoạn `Temporal` dưới đây không nằm trong `run.sh`; nó đã được chạy riêng trên Node.js 26.15.

```js
// Node.js 26 or newer
const start = Temporal.PlainDate.from('2026-01-31');
start.add({ months: 1 }).toString(); // '2026-02-28'
```

# Ví dụ

## Ví dụ mẫu (I Do)

### Một thời điểm, hai múi giờ

```javascript
const meeting = new Date('2026-03-01T14:30:00+07:00');

console.log(meeting.toISOString());
console.log(meeting.getTime());

const show = (timeZone) =>
  new Intl.DateTimeFormat('vi-VN', { dateStyle: 'full', timeStyle: 'short', timeZone }).format(meeting);

console.log(show('Asia/Ho_Chi_Minh'));
console.log(show('America/New_York'));
```

Kết quả của `demo.mjs`:

```
2026-03-01T07:30:00.000Z
1772350200000
lúc 14:30 Chủ Nhật, 1 tháng 3, 2026
lúc 02:30 Chủ Nhật, 1 tháng 3, 2026
```

- Chuỗi đầu vào có `+07:00` nên không mơ hồ. `toISOString()` luôn in theo UTC, có chữ `Z` ở cuối.
- Cùng một thời điểm: ở New York vẫn là 2 giờ 30 sáng.
- Tên múi giờ dạng `Asia/Ho_Chi_Minh` tốt hơn `+07:00` cho những nơi có giờ mùa hè.

### Cộng trừ ngày

```javascript
const DAY = 24 * 60 * 60 * 1000;

const start = new Date('2026-02-27T00:00:00Z');
const end = new Date('2026-03-02T00:00:00Z');
console.log('days between:', (end - start) / DAY);

const nextWeek = new Date(start);
nextWeek.setUTCDate(nextWeek.getUTCDate() + 7);
console.log('a week later:', nextWeek.toISOString().slice(0, 10), '| original:', start.toISOString().slice(0, 10));
```

Kết quả của `arithmetic.mjs`:

```
days between: 3
a week later: 2026-03-06 | original: 2026-02-27
```

- Trừ hai `Date` ra số mili giây.
- `setUTCDate` tự tràn sang tháng sau. Nó **sửa** đối tượng, nên ta chép ra trước.
- Dùng các hàm có `UTC` khi tính toán, để kết quả không phụ thuộc múi giờ của máy.

### Tiền, thời gian tương đối, thứ tự chữ cái

```javascript
const vnd = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' });
const usd = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
console.log(vnd.format(1250000), '|', usd.format(1250.5));

const relative = new Intl.RelativeTimeFormat('vi', { numeric: 'auto' });
console.log(relative.format(-1, 'day'), '|', relative.format(3, 'hour'));

const names = ['Ánh', 'Bình', 'An', 'Đức', 'Dung'];
console.log('sort():          ', names.toSorted());
console.log('Intl.Collator vi:', names.toSorted(new Intl.Collator('vi').compare));
```

Kết quả của `formats.mjs`:

```
1.250.000 ₫ | $1,250.50
Hôm qua | sau 3 giờ nữa
sort():           [ 'An', 'Bình', 'Dung', 'Ánh', 'Đức' ]
Intl.Collator vi: [ 'An', 'Ánh', 'Bình', 'Dung', 'Đức' ]
```

`sort()` xếp theo mã ký tự, nên `Ánh` và `Đức` bị đẩy xuống cuối. `Collator` xếp theo bảng chữ cái tiếng Việt.

## Cùng làm (We Do): hôm nay là ngày nào?

Báo cáo bán hàng gom đơn theo ngày **ở Việt Nam**. Đơn đặt lúc 18:30 UTC thuộc ngày nào?

```js
function dayInZone(date, timeZone) {
  return new Intl.DateTimeFormat('en-CA', { dateStyle: 'short', ____ }).format(____);
}

const lateNight = new Date('2026-03-01T18:30:00Z');
console.log(dayInZone(lateNight, 'UTC'), dayInZone(lateNight, '____'));
```

Gợi ý: 18:30 cộng 7 giờ là mấy giờ? Ngày có đổi không? (Kiểu `en-CA` in ngày dạng `năm-tháng-ngày`.)

Đáp án (`we_do.mjs`):

```javascript
function dayInZone(date, timeZone) {
  return new Intl.DateTimeFormat('en-CA', { dateStyle: 'short', timeZone }).format(date);
}

const lateNight = new Date('2026-03-01T18:30:00Z');
console.log(dayInZone(lateNight, 'UTC'), dayInZone(lateNight, 'Asia/Ho_Chi_Minh'));
```

```
2026-03-01 2026-03-02
```

Cắt chuỗi `toISOString().slice(0, 10)` cho ngày theo UTC, nên mọi đơn trước 7 giờ sáng ở Việt Nam bị tính sang hôm trước.

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `daysUntil(dateText, today)`: số ngày giữa hai ngày trên lịch. Thử qua cuối tháng 2 năm nhuận.
2. `isRealDate(text)`: `'2026-02-29'` đúng dạng nhưng không tồn tại. Phát hiện thế nào?
3. `timeAgo(date, now)`: `'3 phút trước'`, `'Hôm qua'`.

```javascript
// module: solutions for the exercises
const DAY = 24 * 60 * 60 * 1000;

export function daysUntil(dateText, today) {
  return Math.round((Date.parse(`${dateText}T00:00:00Z`) - Date.parse(`${today}T00:00:00Z`)) / DAY);
}

export function isRealDate(text) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) {
    return false;
  }
  const date = new Date(`${text}T00:00:00Z`);
  return !Number.isNaN(date.getTime()) && date.toISOString().startsWith(text);
}

const UNITS = [['day', DAY], ['hour', DAY / 24], ['minute', DAY / 1440], ['second', 1000]];

export function timeAgo(date, now) {
  const elapsed = now - date;
  const [unit, size] = UNITS.find(([, length]) => elapsed >= length) ?? ['second', 1000];
  return new Intl.RelativeTimeFormat('vi', { numeric: 'auto' }).format(-Math.floor(elapsed / size), unit);
}
```

Bài 2: `Date` có thể tự đẩy ngày 29 sang 1 tháng 3, nên in ngược ra rồi so với chuỗi ban đầu. Cả ba hàm đều nhận ngày hiện tại làm tham số, để test được (bài 033).

# Lỗi hay gặp

`misconceptions.mjs` giả lập máy đặt ở New York:

```javascript
process.env.TZ = 'America/New_York';

console.log('month 1 is February:', new Date(2026, 1, 1).toDateString());
console.log('date only means UTC:', new Date('2026-03-01').toDateString());
console.log('with a time means local:', new Date('2026-03-01T00:00').toDateString());

const invalid = new Date('hôm nay');
console.log('no error on bad input:', String(invalid), Number.isNaN(invalid.getTime()));

const rolled = new Date('2026-01-31T00:00:00Z');
rolled.setUTCMonth(1);
console.log('January 31 plus a month:', rolled.toISOString().slice(0, 10));

const a = new Date(0);
const b = new Date(0);
console.log('same moment:', a === b, a.getTime() === b.getTime());
```

```
month 1 is February: Sun Feb 01 2026
date only means UTC: Sat Feb 28 2026
with a time means local: Sun Mar 01 2026
no error on bad input: Invalid Date true
January 31 plus a month: 2026-03-03
same moment: false true
```

1. **Tháng đếm từ 0.** `new Date(2026, 1, 1)` là tháng **hai**.
2. **Chuỗi chỉ có ngày được hiểu là UTC**, còn chuỗi có giờ thì theo giờ máy. Ở New York, `'2026-03-01'` hiện thành 28 tháng 2.
3. **Chuỗi sai không báo lỗi.** Nhận về `Invalid Date` và nó lan đi khắp nơi. Kiểm tra bằng `Number.isNaN(date.getTime())`.
4. **Cộng tháng vào ngày 31.** 31 tháng 1 thành 3 tháng 3. `Temporal` xử lý đúng việc này.
5. **So hai `Date` bằng `===`.** Đó là hai object khác nhau. So `getTime()`; `<` và `>` thì dùng trực tiếp được.

# Tóm tắt

- `Date` là một thời điểm, không có múi giờ.
- Lưu bằng ISO UTC, đổi múi giờ khi hiển thị.
- `Intl` lo ngày, số, tiền và thứ tự chữ cái theo từng nước.
- Tính toán bằng các hàm `UTC`, và chép ra trước khi sửa.
- `Temporal` tách riêng thời điểm và ngày trên lịch.

Bài tiếp theo: `038-project-log-parser`, ghép regex, `Map`, ngày giờ và test.
