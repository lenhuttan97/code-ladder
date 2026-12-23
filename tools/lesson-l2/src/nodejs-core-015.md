title: Test với node:test: mock, thời gian giả và server thật

# Mục tiêu

Sau bài này, người học làm được:

1. Tổ chức test bằng `describe`, `it` và `beforeEach`.
2. Thay cơ sở dữ liệu và email bằng mock, rồi kiểm tra chúng được gọi đúng.
3. Test code có `setTimeout` mà không phải chờ.
4. Test một HTTP server qua cổng thật, và đọc báo cáo độ phủ.

# Giải thích

`nodejs/javascript#033` test các hàm thuần: đưa vào, lấy ra, so sánh. Code thật còn gọi cơ sở dữ liệu, gửi email, đọc đồng hồ. Test mà gửi email thật thì chậm, không ổn định, và làm phiền khách hàng.

## Đưa phụ thuộc từ ngoài vào

Nếu `orders.mjs` tự `import` module gửi email thì rất khó thay. Nếu nó **nhận** `mailer` làm tham số thì test đưa vào bản giả. Đây là *dependency injection*, và nó giúp ích cả ngoài việc test.

## Mock

**Mock** là hàm giả có ghi chép: được gọi mấy lần, với tham số nào. `mock.fn(cách_cư_xử)` tạo ra nó.

Chỉ mock những gì ở **ranh giới**: mạng, cơ sở dữ liệu, thời gian, ngẫu nhiên. Mock cả các hàm nội bộ thì test chỉ còn chép lại code, và hỏng mỗi khi bạn dọn dẹp.

## Bốn phần của một test tốt

1. **Chuẩn bị** dữ liệu.
2. **Làm** một việc.
3. **Kiểm tra** kết quả nhìn thấy được.
4. Độc lập: chạy một mình hay chạy cùng test khác đều như nhau.

# Ví dụ

## Ví dụ mẫu (I Do)

### Dịch vụ đặt hàng

`orders.mjs` nhận kho, bộ gửi mail và cả đồng hồ:

@@code orders.mjs

`orders.test.mjs`:

@@code orders.test.mjs

- `beforeEach` tạo mock **mới** cho mỗi test, nên số lần gọi không cộng dồn.
- Test thứ ba quan trọng nhất: hết hàng thì không chỉ báo lỗi, mà còn **không lưu gì** và không gửi mail.
- Email hỏng không được làm mất đơn hàng. Quy tắc đó giờ có một test bảo vệ.
- Vòng `for` tạo năm test, mỗi giá trị sai một test có tên riêng.

Chạy `node --test orders.test.mjs`, và dòng cuối là độ phủ của `orders.mjs`:

@@out report.mjs

Ba cột phần trăm là: dòng, nhánh, hàm. Hàm chưa được chạy là `now` mặc định, vì test luôn đưa đồng hồ của mình vào. Độ phủ cho biết chỗ **chưa** được chạy. 100% không có nghĩa là đúng: một test không có `assert` vẫn làm tăng con số này. Độ phủ trong Node.js 22 còn là tính năng thử nghiệm.

### Thời gian giả

`debounce` chỉ chạy hàm khi người dùng ngừng gõ 300 ms (`debounce.mjs`):

@@code debounce.mjs

`debounce.test.mjs`:

@@code debounce.test.mjs

`tick(299)` tua đồng hồ giả. Test chạy tức thì, và kiểm tra được đúng ranh giới 299 với 300 ms. `t.mock` tự khôi phục khi test kết thúc.

### Server thật

`server.test.mjs`:

@@code server.test.mjs

`listen(0)` xin hệ điều hành một cổng trống bất kỳ, nên nhiều bộ test chạy cùng lúc không đụng nhau. `before` và `after` chạy một lần cho cả file.

## Cùng làm (We Do): lưu hỏng thì sao?

Viết test: khi `store.saveOrder` ném lỗi, `place` phải thất bại và **không** gửi email.

```js
it('sends nothing when saving fails', async () => {
  store.saveOrder.mock.mockImplementation(async () => {
    ____;
  });
  await assert.____(service.place(request), /disk full/);
  assert.equal(____, 0);
});
```

Gợi ý: kiểm tra cuối đọc số lần gọi của mock nào?

Đáp án: `throw new Error('disk full')`; `rejects`; `mailer.send.mock.callCount()`.

## Tự làm (You Do)

1. Thêm quy tắc "một email chỉ được đặt tối đa 3 đơn mỗi ngày". Viết test **trước**.
2. Viết hàm `retry(fn, times)` và test nó bằng mock: lỗi hai lần rồi thành công. Kiểm tra số lần gọi.
3. Chạy `node --test --watch` rồi sửa code. Điều gì xảy ra khi lưu file?
4. Chỉ chạy những test có chữ "stock" trong tên. Tìm cờ `--test-name-pattern`.

Gợi ý bài 1: kho cần thêm `countOrders(email, day)`. Đồng hồ được đưa vào nên test chọn được ngày.

# Lỗi hay gặp

`misconceptions.mjs` chạy bốn bộ test, bộ nào cũng có vấn đề:

@@out misconceptions.mjs

1. **Thiếu `await` trước `assert.rejects`.** Hàm `save` không hề ném lỗi, nên test phải hỏng, nhưng nó vẫn đạt. Có `await` thì mới báo hỏng.
2. **Kiểm tra nằm trong callback không ai chờ.** Test xong trước khi callback chạy.
3. **Dùng chung trạng thái giữa các test.** Test thứ hai hỏng chỉ vì test thứ nhất chạy trước. Tạo dữ liệu trong `beforeEach`.
4. **Kiểm tra quá chi tiết cách làm.** `assert.equal(store.getStock.mock.callCount(), 1)` sẽ hỏng khi bạn thêm bộ nhớ đệm dù hành vi vẫn đúng. Kiểm tra kết quả, trừ khi số lần gọi *chính là* yêu cầu (như "gửi đúng một email").

# Tóm tắt

- Đưa phụ thuộc vào qua tham số để thay được bằng mock.
- Mock ở ranh giới; kiểm tra kết quả và tác dụng phụ quan trọng.
- `mock.timers` cho code có thời gian; `listen(0)` cho server.
- Mỗi test tự chuẩn bị dữ liệu và luôn `await`.
- Độ phủ chỉ ra chỗ thiếu test, không chứng minh code đúng.

Bài tiếp theo: `016-process-errors-shutdown`, khi cả tiến trình gặp chuyện.
=====QUIZ
# Quiz: Test với node:test

Trả lời mà không mở lại bài.

1. Vì sao `createOrderService` nhận `mailer` và `now` làm tham số?
2. Nên mock thứ nào: hàm tính thuế trong cùng dự án, API thanh toán, `Date`, `Math.random`? Vì sao?
3. Viết dòng kiểm tra "email được gửi đúng một lần, tới `a@b.c`".
4. Test đơn hết hàng chỉ có `assert.rejects`. Nó bỏ sót điều gì?
5. Test một hàm đợi 5 phút mà không phải chờ 5 phút: làm thế nào?
6. Vì sao dùng `listen(0)` thay vì `listen(3000)` trong test?
7. Hai test đạt khi chạy riêng nhưng hỏng khi chạy cùng nhau. Nguyên nhân thường gặp?
8. Độ phủ 100% có nghĩa là không còn bug không? Cho ví dụ.

<details><summary>Đáp án gợi ý</summary>

1. Để test đưa vào bản giả, và để kết quả không phụ thuộc giờ thật.
2. API thanh toán, `Date`, `Math.random`: ở ranh giới hoặc không đoán trước được. Hàm tính thuế thì dùng thật.
3. `assert.equal(mailer.send.mock.callCount(), 1); assert.equal(mailer.send.mock.calls[0].arguments[0], 'a@b.c');`
4. Đơn có thể vẫn được lưu hoặc email vẫn được gửi.
5. Bật `mock.timers` rồi `tick(5 * 60_000)`.
6. Cổng cố định dễ bị chiếm khi chạy nhiều test hoặc khi server đang mở.
7. Dùng chung trạng thái.
8. Không. Dòng được chạy nhưng kết quả sai không ai kiểm tra, hoặc thiếu hẳn một trường hợp cần xử lý.

</details>
