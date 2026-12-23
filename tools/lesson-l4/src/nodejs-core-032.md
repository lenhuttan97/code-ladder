title: "Capstone: dạy event loop bằng một người đầu bếp"
+ https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick
+ https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop

# Mục tiêu

Sau bài này, người học làm được:

1. Dạy event loop cho người mới bằng hai ví dụ chỉ khác nhau một chỗ.
2. Chọn hình ảnh đời thường và chỉ ra nơi nó hết đúng.
3. Trả lời câu hỏi khó hơn mà không làm rối bài giảng.
4. Thu phản hồi và sửa bài giảng.

# Giải thích

`nodejs/javascript` bài 050 dạy thứ tự chạy của timer và promise. Ở track này, câu hỏi sát công việc hơn: một thread phục vụ hàng nghìn người bằng cách nào, và khi nào thì không phục vụ nổi?

## Hai ví dụ đối chứng

Cách rõ nhất để dạy một cơ chế là hai chương trình **chỉ khác nhau một chỗ** mà kết quả khác hẳn. Người nghe tự nhìn ra nguyên nhân, vì không còn gì khác để đổ lỗi.

## Hình ảnh và giới hạn của nó

Event loop giống như một đầu bếp duy nhất. Hầm súp thì để lò làm, đầu bếp quay sang món khác. Thái rau thì phải tự tay làm, không làm được việc nào khác.

Hình ảnh này hết đúng ở vài chỗ: bếp thật có thể thuê thêm người nhanh chóng, đầu bếp có thể dừng dao giữa chừng còn JavaScript thì không. Biết chỗ hết đúng giúp bạn trả lời khi người nghe đẩy hình ảnh đi xa.

# Ví dụ

## Ví dụ mẫu (I Do): ba khách, một đầu bếp

> "Ba khách gọi món, mỗi món hầm 0,3 giây. Một đầu bếp. Bao lâu thì xong cả ba?"

*Người nghe hay đáp 0,9.*

@@code one_cook.mjs

@@out one_cook.mjs

> "0,3 giây cho cả ba. Trong lúc chờ lò, đầu bếp nhận món tiếp theo. `await wait` là đưa món vào lò."

> "Giờ tôi đổi đúng một chỗ: thay vì hầm, đầu bếp phải tự thái 0,3 giây."

@@code cook_chops.mjs

@@out cook_chops.mjs

> "0,3 rồi 0,6 rồi 0,9. Cùng `Promise.all`, cùng `async`. Khác ở chỗ đầu bếp bận tay."

*Dừng lại và hỏi: vậy chữ `async` có làm code nhanh lên không?*

> "Không. Node.js phục vụ được nhiều người vì phần lớn công việc web là chờ. Việc nào phải tính lâu thì mọi người cùng đợi."

**Kiểm tra**: "Trang của bạn có endpoint xuất báo cáo, tính 4 giây. Người đang xem trang chủ thấy gì?"

## Khi người nghe hỏi khó hơn

Chuẩn bị trước ba câu hỏi, mỗi câu một câu trả lời ngắn:

| Câu hỏi | Trả lời ngắn | Để dành |
|---|---|---|
| "Ai trông lò?" | hệ điều hành với mạng, và một nhóm thread phụ với file | thread pool của libuv (022) |
| "Thế `setImmediate` để làm gì?" | nhường chỗ giữa hai đoạn việc | thứ tự các pha |
| "Sao không thuê bốn đầu bếp?" | được, đó là worker và cluster | 019, 020, 031 |

Nếu họ muốn đi tiếp, mở ví dụ về thứ tự:

@@code phases.mjs

@@out phases.mjs

Bên trong callback đọc file, `immediate` luôn đứng trước `timeout`, vì pha kiểm tra tới ngay sau pha nhận dữ liệu. Ngoài callback như vậy, thứ tự hai dòng này có thể đổi giữa các lần chạy. Đừng đưa trường hợp không ổn định đó vào bài giảng.

## Cùng làm (We Do): từ bài giảng tới lời khuyên

Người nghe hỏi: "Vậy tôi phải tính tổng 100 triệu số thì làm sao?" Hoàn thành hàm:

```js
for (let start = 0; start < count; start += slice) {
  for (let n = start; n < Math.min(count, start + slice); n++) total += n;
  ____;   // nhường chỗ cho người khác
}
```

Đáp án (`fixed.mjs`):

@@code fixed.mjs

@@out fixed.mjs

Đầu bếp thái một ít, ngẩng lên nhận món, rồi thái tiếp. Tổng thời gian không giảm, nhưng không ai bị bỏ quên. Việc nặng hơn nữa thì chuyển sang worker thread.

Vì sao dùng `setImmediate` mà không dùng `await null`? Promise được phục vụ hết trước khi quay lại vòng lặp, nên `await null` không nhường chỗ cho mạng và timer.

## Tự làm (You Do)

1. Giảng lại bài này bằng lời của bạn, dùng một hình ảnh khác. Ghi ra hai chỗ hình ảnh đó hết đúng.
2. Hoặc chọn chủ đề khác của track với cặp ví dụ đối chứng: có và không có back-pressure (023), giỏ hàng riêng và chung (031), hai cách nạp cùng một package (029).
3. Giảng cho một người. Ghi lại dự đoán, câu hỏi họ đặt ra, và chỗ họ gật đầu mà sau đó trả lời sai.
4. Sửa bài giảng đúng một chỗ dựa trên ghi chép, rồi giảng cho người thứ hai.

# Lỗi hay gặp

## 1. "Node.js đơn luồng"

Câu này làm người nghe nghĩ không thể dùng nhiều nhân. Nói chính xác: **mã JavaScript của bạn** chạy trên một thread chính; Node.js còn có thread pool, và bạn tạo được worker.

## 2. Hai ví dụ khác nhau nhiều chỗ

Một bên dùng `fetch`, bên kia dùng vòng lặp với số lượng khác. Người nghe không biết điều gì gây ra khác biệt. Sửa: chép file thứ nhất, đổi một dòng.

## 3. Bám vào hình ảnh quá lâu

Sau mười phút, cả lớp bàn chuyện nhà bếp. Sửa: dùng hình ảnh để mở đầu, rồi quay về code và gọi đúng tên: event loop, callback, chặn.

## 4. Dạy sáu pha của libuv cho người mới

Họ chưa có câu hỏi nào cần tới các pha. Sửa: chỉ dạy "chờ thì nhường, tính thì chặn". Phần còn lại dành cho bài 022.

# Tóm tắt

- Hai ví dụ khác nhau một chỗ là bằng chứng rõ nhất.
- Chờ thì đầu bếp rảnh tay; tính thì mọi người cùng đợi.
- Hình ảnh nào cũng có chỗ hết đúng; biết trước chỗ đó.
- Chuẩn bị câu trả lời ngắn cho ba câu hỏi khó.
- Sửa bài giảng dựa trên dự đoán và câu hỏi của người nghe.

Đây là bài cuối của `nodejs/core`. Đi tiếp với `nodejs/express` hoặc `nodejs/nestjs`.
=====QUIZ
# Quiz: Dạy event loop

Trả lời mà không mở lại bài.

1. Ba việc, mỗi việc chờ 0,3 giây, chạy bằng `Promise.all`. Bao lâu? Nếu mỗi việc tính 0,3 giây thì sao?
2. Vì sao hai ví dụ đối chứng chỉ nên khác nhau một chỗ?
3. Hình ảnh đầu bếp hết đúng ở chỗ nào? Nêu một chỗ.
4. Sửa câu "Node.js là đơn luồng" cho chính xác.
5. Vì sao `await null` trong vòng lặp không giúp các yêu cầu mạng được phục vụ?
6. Người nghe hỏi về sáu pha của event loop trong bài nhập môn. Bạn xử lý thế nào?
7. Chia nhỏ phép tính bằng `setImmediate`: tổng thời gian có giảm không? Vậy được gì?
8. Viết một câu hỏi kiểm tra cho thấy người nghe hiểu "chặn event loop".

<details><summary>Đáp án gợi ý</summary>

1. Khoảng 0,3 giây; khoảng 0,9 giây.
2. Để khác biệt trong kết quả chỉ có một nguyên nhân có thể.
3. Ví dụ: đầu bếp dừng dao giữa chừng được, còn một đoạn JavaScript thì chạy tới hết.
4. Mã JavaScript của ứng dụng chạy trên một thread chính; Node.js có thread pool và worker thread.
5. Hàng chờ của promise được phục vụ hết trước khi event loop quay lại xử lý mạng và timer.
6. Trả lời một câu ngắn, hẹn phần chi tiết ở bài khác, quay lại câu hỏi chính.
7. Không giảm, có khi tăng chút ít. Được cái những người khác không phải chờ tới hết.
8. Ví dụ: "Endpoint tính 4 giây đang chạy, người khác mở trang chủ thì bao lâu mới thấy, vì sao?"

</details>
