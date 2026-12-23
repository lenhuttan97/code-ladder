title: Ngày giờ, múi giờ và định dạng theo từng nước
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl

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
`Date`; đoạn `Temporal` dưới đây **chưa được chạy** ở đây.

```js
// Node.js 26 or newer
const start = Temporal.PlainDate.from('2026-01-31');
start.add({ months: 1 }).toString(); // '2026-02-28'
```

# Ví dụ

## Ví dụ mẫu (I Do)

### Một thời điểm, hai múi giờ

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

- Chuỗi đầu vào có `+07:00` nên không mơ hồ. `toISOString()` luôn in theo UTC, có chữ `Z` ở cuối.
- Cùng một thời điểm: ở New York vẫn là 2 giờ 30 sáng.
- Tên múi giờ dạng `Asia/Ho_Chi_Minh` tốt hơn `+07:00` cho những nơi có giờ mùa hè.

### Cộng trừ ngày

@@code arithmetic.mjs

Kết quả của `arithmetic.mjs`:

@@out arithmetic.mjs

- Trừ hai `Date` ra số mili giây.
- `setUTCDate` tự tràn sang tháng sau. Nó **sửa** đối tượng, nên ta chép ra trước.
- Dùng các hàm có `UTC` khi tính toán, để kết quả không phụ thuộc múi giờ của máy.

### Tiền, thời gian tương đối, thứ tự chữ cái

@@code formats.mjs

Kết quả của `formats.mjs`:

@@out formats.mjs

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

@@code we_do.mjs

@@out we_do.mjs

Cắt chuỗi `toISOString().slice(0, 10)` cho ngày theo UTC, nên mọi đơn trước 7 giờ sáng ở Việt Nam bị tính sang hôm trước.

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `daysUntil(dateText, today)`: số ngày giữa hai ngày trên lịch. Thử qua cuối tháng 2 năm nhuận.
2. `isRealDate(text)`: `'2026-02-29'` đúng dạng nhưng không tồn tại. Phát hiện thế nào?
3. `timeAgo(date, now)`: `'3 phút trước'`, `'Hôm qua'`.

@@code you_do.mjs

Bài 2: `Date` có thể tự đẩy ngày 29 sang 1 tháng 3, nên in ngược ra rồi so với chuỗi ban đầu. Cả ba hàm đều nhận ngày hiện tại làm tham số, để test được (bài 033).

# Lỗi hay gặp

`misconceptions.mjs` giả lập máy đặt ở New York:

@@code misconceptions.mjs

@@out misconceptions.mjs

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
=====QUIZ
# Quiz: Ngày giờ và Intl

Trả lời mà không mở lại bài.

1. `Date` lưu gì bên trong? Nó có nhớ múi giờ không?
2. Vì sao nên lưu thời điểm bằng UTC rồi mới đổi khi hiển thị?
3. `new Date(2026, 0, 31)` là ngày nào?
4. `new Date('2026-05-10')` và `new Date('2026-05-10T00:00')` khác nhau thế nào trên máy ở Việt Nam?
5. Người dùng sinh ngày 2000-02-29. Đây là thời điểm hay ngày trên lịch? Nên lưu dạng gì?
6. Viết đoạn in `1250000` thành tiền Việt.
7. Danh sách tên khách tiếng Việt sắp bằng `sort()` bị sai chỗ nào? Sửa ra sao?
8. `if (order.date === today)` với hai `Date` cùng thời điểm luôn sai. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Số mili giây từ 1970-01-01 UTC. Không.
2. Một thời điểm chỉ có một giá trị UTC, so sánh và sắp xếp được, không phụ thuộc máy.
3. 31 tháng 1: tháng đếm từ 0.
4. Chuỗi đầu là 0 giờ UTC, tức 7 giờ sáng ở Việt Nam; chuỗi sau là 0 giờ sáng ở Việt Nam.
5. Ngày trên lịch. Lưu chuỗi `'2000-02-29'` hoặc `Temporal.PlainDate`.
6. `new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(1250000)`.
7. Tên bắt đầu bằng chữ có dấu nằm cuối danh sách. Dùng `new Intl.Collator('vi').compare`.
8. `===` so danh tính của object. So `getTime()`.

</details>
