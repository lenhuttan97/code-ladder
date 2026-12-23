title: Mini-project: đọc log và báo cáo lỗi theo giờ
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat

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

@@code logReport.mjs

Lý do của từng quyết định:

- `parseLine` trả về `null` cho dòng hỏng thay vì ném lỗi: dòng hỏng là chuyện **bình thường** trong log thật. `summarise` là nơi duy nhất đếm.
- Regex chỉ kiểm tra **hình dạng**. `2026-13-45T99:00:00Z` đúng dạng nhưng không phải ngày thật, nên cần thêm bước kiểm tra `Invalid Date`.
- Giờ lấy qua `Intl.DateTimeFormat` có `timeZone`. Tạo bộ định dạng **một lần** ngoài vòng lặp, vì tạo nó khá tốn.
- `replace(/\d+/g, '#')` biến hai thông điệp chỉ khác số thành cùng một chuỗi, rồi `Set` bỏ trùng.
- `y - x || a.localeCompare(b)`: số lượng bằng nhau thì xếp theo tên, để kết quả luôn cố định.

File mẫu (`sample.log`) có một dòng lạ, một dòng trống và một dòng ngày sai. Chạy `demo.mjs`:

@@code demo.mjs

@@out demo.mjs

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

@@code logReport.test.mjs

`01:59:59` và `02:00:00` nằm ở hai giờ khác nhau: test ranh giới bắt được lỗi làm tròn. Bài 3: chỉ `parseLines` phải đổi thành `async function*`, và `summarise` dùng `for await`.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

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
=====QUIZ
# Quiz: Phân tích log

Trả lời mà không mở lại bài.

1. Vì sao `parseLine` trả về `null` thay vì ném lỗi?
2. Regex đã khớp mà vẫn phải kiểm tra `Invalid Date`. Cho một ví dụ.
3. Log ghi 23:10 UTC. Ở Việt Nam là mấy giờ, ngày nào?
4. Viết đoạn đếm số lần xuất hiện của mỗi `service` bằng `Map`.
5. Hai thông điệp `user 5 not found` và `user 81 not found` cần gom làm một. Viết biểu thức.
6. Phần nào phải sửa nếu báo cáo cần xuất JSON thay vì chữ? Phần nào giữ nguyên?
7. Vì sao tạo `Intl.DateTimeFormat` bên ngoài vòng lặp?
8. Báo cáo ghi "0 lỗi, bỏ qua 5000 dòng". Bạn nên nghi ngờ điều gì?

<details><summary>Đáp án gợi ý</summary>

1. Dòng hỏng là chuyện thường trong log; một dòng không nên dừng cả báo cáo.
2. `2026-13-45T99:00:00Z`: đúng số chữ số, sai ý nghĩa.
3. 6:10 sáng ngày hôm sau.
4. `counts.set(service, (counts.get(service) ?? 0) + 1)` trong vòng lặp.
5. `message.replace(/\d+/g, '#')`.
6. Chỉ `render`. `parseLine`, `parseLines`, `summarise` giữ nguyên.
7. Tạo nó tốn thời gian, và nó dùng lại được cho mọi dòng.
8. Định dạng log đã đổi và regex không còn khớp.

</details>
