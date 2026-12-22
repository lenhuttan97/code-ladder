---
title: ""Capstone: dạy closure hoặc event loop cho người mới""
track: nodejs/javascript
level: L4
prereqs:
  - tracks/nodejs/javascript/L4-master/048-engine-internals
  - tracks/nodejs/javascript/L4-master/049-language-evolution
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Thu một chủ đề khó thành một câu hỏi có đáp án nhìn thấy được.
2. Dùng ví dụ mà người nghe đoán sai trước khi giải thích.
3. Nói cơ chế bằng lời thường, đúng trong phạm vi đã nêu.
4. Kiểm tra người nghe bằng một đoạn code mới.

# Giải thích

Closure và event loop là hai chủ đề người học JavaScript hay thuộc định nghĩa mà vẫn viết sai. Dạy lại chúng là cách kiểm tra bạn hiểu tới đâu.

## Câu hỏi tốt thì chạy được

- "Closure là gì?" dẫn tới định nghĩa.
- "Vì sao hai cửa hàng đếm số riêng dù dùng chung một hàm?" dẫn tới ví dụ.

Hãy đổi mọi câu hỏi loại một thành loại hai.

## Nói rõ phạm vi

Khi dạy event loop cho người mới, bạn sẽ bỏ qua các pha của libuv, `nextTick` và thread pool. Bỏ qua là đúng. Nói sai thì không. Ví dụ "timer chạy đúng giờ" là sai; "timer chạy **không sớm hơn** giờ đã đặt" là đúng và cũng dễ hiểu như vậy.

# Ví dụ

## Ví dụ mẫu (I Do): vì sao `setTimeout(..., 0)` chạy sau cùng?

`order_demo.mjs`:

```javascript
console.log('1. order coffee');
setTimeout(() => console.log('4. timer rings'), 0);
Promise.resolve().then(() => console.log('3. promise answers'));
console.log('2. sit down');
```

Lời giảng:

> "Các dòng được viết theo thứ tự 1, 4, 3, 2. Timer đặt 0 mili giây. Bạn đoán thứ tự in ra?"

*Nhiều người đoán 4 đứng thứ hai, vì 0 nghĩa là ngay.*

```
1. order coffee
2. sit down
3. promise answers
4. timer rings
```

> "JavaScript làm xong việc đang làm rồi mới ngó tới việc khác. `setTimeout` không chạy hàm. Nó gửi hàm vào hàng chờ."

*Một câu cho cơ chế chính.*

> "Có hai hàng chờ. Hàng của promise được phục vụ hết trước, rồi mới tới hàng của timer."

*Hai hàng là đủ cho người mới. Tên gọi microtask và macrotask để sau, nếu họ hỏi.*

> "Vậy nếu việc đang làm kéo dài thì sao?"

```javascript
const start = performance.now();
setTimeout(() => {
  const waited = performance.now() - start;
  console.log('asked for 10 ms, waited at least 200 ms:', waited >= 200);
}, 10);

while (performance.now() - start < 200);
console.log('loop finished');
```

```
loop finished
asked for 10 ms, waited at least 200 ms: true
```

> "Timer xin 10 mili giây, phải đợi 200. Con số trong `setTimeout` là sớm nhất, không phải chính xác."

*Đây là phần có ích trong công việc: vòng lặp nặng làm đứng cả trang web.*

**Kiểm tra** bằng code chưa thấy:

`transfer.mjs`:

```javascript
const log = [];
async function pay() {
  log.push('pay starts');
  await null;
  log.push('pay ends');
}

pay();
log.push('next customer');
await null;
console.log(log.join(' -> '));
```

```
pay starts -> next customer -> pay ends
```

Hỏi: vì sao "next customer" chen vào giữa? Người trả lời "`await` nhường chỗ cho phần code còn lại" là đã nối được với cơ chế.

## Cùng làm (We Do): bài giảng về closure

`closure_demo.mjs`:

```javascript
function makeCounter() {
  let count = 0;
  return () => ++count;
}

const shopA = makeCounter();
const shopB = makeCounter();
console.log(shopA(), shopA(), shopA());
console.log(shopB());
```

```
1 2 3
1
```

Hoàn thành khung:

```
Câu hỏi:        vì sao hai cửa hàng đếm riêng?
Người mới đoán: dòng cuối in ____
Kết quả:        ____
Cơ chế:         mỗi lần gọi makeCounter tạo ra ____; hàm trả về ____
Dùng ở đâu:     ____
Kiểm tra:       ____
```

Đáp án tham khảo: 4; 1; một biến `count` mới; vẫn giữ được đường tới biến đó dù `makeCounter` đã chạy xong; giữ trạng thái riêng cho mỗi nút bấm, mỗi kết nối; "nếu khai báo `count` ở ngoài hàm thì in ra gì?" (1 2 3 rồi 4).

Câu kiểm tra cuối rất đáng giá: nó đổi đúng một thứ, và người nghe phải dùng cơ chế mới trả lời được.

## Tự làm (You Do)

1. Chọn một câu hỏi: `this` mất khi truyền phương thức làm callback; `==` với `===`; vì sao sửa object trong hàm lại đổi bên ngoài (045).
2. Viết ví dụ dưới 15 dòng. Chạy năm lần phải ra cùng kết quả. Nếu dùng timer, so bằng "ít nhất", đừng in số mili giây.
3. Viết lời giảng: câu hỏi, đoán, chạy, cơ chế, chỗ dùng, kiểm tra.
4. Giảng cho một người và ghi lại dự đoán của họ.

Tiêu chí tự chấm: câu hỏi có đáp án in ra màn hình; tối đa ba từ mới; mọi câu giản lược vẫn đúng; câu kiểm tra dùng code chưa xuất hiện.

# Lỗi hay gặp

## 1. Giảng bằng sơ đồ trước khi có ví dụ

Sơ đồ call stack, web API, queue có năm ô và sáu mũi tên. Người nghe chưa có câu hỏi nào để sơ đồ trả lời. Sửa: cho đoán sai trước, vẽ sau, và chỉ vẽ phần đang dùng.

## 2. Nói "JavaScript chạy song song nhờ async"

`async` cho phép **chờ** nhiều việc cùng lúc. Code JavaScript trên một thread vẫn chạy từng đoạn một; `blocked_demo.mjs` cho thấy điều đó.

## 3. In ra thời gian đo được

`waited 203.7 ms` đổi mỗi lần chạy, và người nghe chú ý vào con số lẻ. Sửa: in câu so sánh đúng/sai.

## 4. Dùng `var` trong vòng lặp để dạy closure

Ví dụ kinh điển đó trộn hai chuyện: closure và phạm vi của `var`. Code ngày nay dùng `let`. Sửa: dạy closure bằng bộ đếm, để `var` cho bài đọc code cũ.

# Tóm tắt

- Đổi "là gì" thành "vì sao kết quả lại thế này".
- Cho đoán sai, rồi giải thích bằng một cơ chế.
- Giản lược được, nói sai thì không.
- Ví dụ phải cho cùng kết quả ở mọi lần chạy.
- Câu kiểm tra dùng code mới, đổi đúng một thứ.

Đây là bài cuối của `nodejs/javascript`. Đi tiếp với `nodejs/core` hoặc `react/core`.
