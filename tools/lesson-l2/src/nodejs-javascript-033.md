title: Gỡ lỗi có phương pháp và test đầu tiên
+ https://nodejs.org/docs/latest-v22.x/api/test.html
+ https://nodejs.org/docs/latest-v22.x/api/assert.html

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc stack trace để tìm đúng dòng cần xem.
2. Dừng chương trình bằng breakpoint và xem giá trị biến từng bước.
3. Viết và chạy test bằng `node:test` và `node:assert/strict`.
4. Biến một bug vừa sửa thành một test, để nó không quay lại.

# Giải thích

Bài 027 dạy chương trình phản ứng với lỗi. Bài này nói về lỗi trong **code của bạn**: tìm ra, sửa, và giữ cho nó không quay lại.

## Quy trình bốn bước

1. **Tái hiện**: tìm đầu vào nhỏ nhất làm lộ lỗi.
2. **Khoanh vùng**: từ chỗ nào giá trị bắt đầu sai?
3. **Đặt giả thuyết và kiểm tra**: "tôi nghĩ `i` bắt đầu từ 1". Xem giá trị, đừng đoán rồi sửa bừa.
4. **Sửa và viết test** cho đúng đầu vào ở bước 1.

## Đọc stack trace

Dòng đầu là **cái gì** sai. Các dòng `at ...` là đường đi: trên cùng là nơi lỗi nổ ra, càng xuống càng gần nơi bắt đầu. Nơi nổ ra thường không phải nơi gây ra.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từ stack trace tới nguyên nhân

@@code stack_trace.mjs

Kết quả của `stack_trace.mjs` (đã rút gọn đường dẫn):

@@out stack_trace.mjs

Đọc từ trên xuống: `product.price` là `undefined`, trong `formatPrice`. Ai đưa `product` vào? `buildLabel`, rồi `main`. Tới `main` thì thấy gõ nhầm `prcie`. Sửa ở `main`, không phải thêm `if` trong `formatPrice`.

### Tìm lỗi sai kết quả bằng breakpoint

Không phải lỗi nào cũng có stack trace. `buggy.mjs` chạy bình thường nhưng cho kết quả sai, vì trung bình phải là 8:

@@code buggy.mjs

@@out buggy.mjs

Cách xem từng bước trong VS Code:

1. Mở file, bấm vào lề trái cạnh số dòng của `total += scores[i];`. Một chấm đỏ hiện ra: đó là **breakpoint**.
2. Mở **Run and Debug**, chọn **Node.js**. Chương trình dừng ở dòng đó, **trước khi** chạy nó.
3. Nhìn ô **Variables**: `i` là 1 ngay ở lần dừng đầu tiên, `total` là 0. Phần tử `scores[0]` đã bị bỏ qua.

Các nút cần nhớ: **Step Over** chạy một dòng; **Step Into** đi vào hàm; **Continue** chạy tới breakpoint kế tiếp. Dòng lệnh `debugger;` trong code cũng tạo ra một điểm dừng khi có debugger. `nodejs/core#013` học kỹ hơn.

`console.log` vẫn hữu ích cho việc nhanh. Hãy in cả tên lẫn giá trị: `console.log({ i, total })`.

### Test đầu tiên

Bản đã sửa (`average.mjs`):

@@code average.mjs

Test (`average.test.mjs`):

@@code average.test.mjs

Chạy bằng `node --test`. Node.js tự tìm các file có tên dạng `*.test.mjs`. Mỗi test gồm một **câu mô tả** và phần kiểm tra. Test đầu tiên chính là bug vừa tìm được: nếu ai đó lại viết `i = 1`, nó báo ngay.

Khi test hỏng, thông báo cho biết chỗ khác nhau. `failing_output.mjs` in một thông báo như vậy:

@@out failing_output.mjs

Dòng có `+` là giá trị thật, dòng có `-` là giá trị mong đợi.

## Cùng làm (We Do): test theo bảng

`slugify('Hello World')` trả về `'hello-world'`. Nhiều trường hợp giống nhau thì gom vào một bảng:

```js
const cases = [
  ['Hello World', 'hello-world'],
  ['  many   spaces  ', ____],
  ['C++ & Java!', ____],
  ['', ____],
];

for (const [title, expected] of cases) {
  test(`slugify(${JSON.stringify(title)})`, () => {
    assert.____(slugify(title), ____);
  });
}
```

Gợi ý: nghĩ tới trường hợp **biên** trước: rỗng, toàn khoảng trắng, ký tự lạ ở đầu và cuối.

Đáp án (`slugify.test.mjs`):

@@code slugify.test.mjs

Hàm được test (`slugify.mjs`):

@@code slugify.mjs

## Tự làm (You Do)

Viết **test trước**, xem nó hỏng, rồi mới viết hàm. Lời giải nằm trong `you_do.mjs` và `you_do.test.mjs`.

1. `parsePrice(text)`: `'30.000₫'` thành `30000`; chuỗi không phải giá thì ném `TypeError`.
2. `isExpired(coupon, now)`: mã giảm giá đã hết hạn chưa? Vì sao nên nhận `now` làm tham số thay vì tự gọi `new Date()`?

@@code you_do.test.mjs

Bài 2: test không phụ thuộc vào ngày bạn chạy nó. Nguyên tắc chung: thời gian, số ngẫu nhiên và mạng nên được **đưa vào**.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Dùng `node:assert` thường.** `equal` của nó so bằng `==`, nên `'8'` bằng `8`. Luôn nhập từ `node:assert/strict`.
2. **So mảng hoặc object bằng `equal`.** Nó so địa chỉ. Dùng `deepEqual`.
3. **So số thập phân bằng `equal`.** Kiểm tra sai số nhỏ hơn một ngưỡng.
4. **Quên `await` trong test bất đồng bộ.** Test kết thúc trước khi kiểm tra xong, và có thể báo đạt. Viết `await assert.rejects(...)`.
5. **Sửa nhiều chỗ một lúc.** Không biết thay đổi nào có tác dụng. Đổi một thứ, chạy lại, rồi mới đổi tiếp.

# Tóm tắt

- Tái hiện, khoanh vùng, kiểm tra giả thuyết, sửa kèm test.
- Stack trace: trên cùng là nơi nổ ra; đi xuống để tìm nguyên nhân.
- Breakpoint cho thấy giá trị thật thay vì đoán.
- `node --test` với `node:test` và `node:assert/strict`.
- Mỗi bug sửa xong để lại một test.

Bài tiếp theo: `034-map-set`, hai cấu trúc thay cho object và mảng khi cần tra nhanh.
=====QUIZ
# Quiz: Gỡ lỗi và test

Trả lời mà không mở lại bài.

1. Nêu bốn bước gỡ lỗi. Vì sao bước đầu là tái hiện?
2. Trong stack trace, dòng `at` trên cùng cho biết điều gì? Vì sao chưa chắc phải sửa ở đó?
3. Khi dừng tại breakpoint, dòng đó đã chạy chưa?
4. Viết một test cho `isEven(n)` với cả trường hợp đúng và sai.
5. `assert.equal([1, 2], [1, 2])` có qua không? Sửa thế nào?
6. Vì sao nhập `node:assert/strict` thay vì `node:assert`?
7. Test sau luôn đạt dù `save` hỏng. Tìm lỗi:

   ```js
   test('save rejects bad data', () => {
     assert.rejects(save(null));
   });
   ```

8. Hàm `greeting()` trả về "Chào buổi sáng" hoặc "Chào buổi tối" theo giờ hiện tại. Làm sao để test được?

<details><summary>Đáp án gợi ý</summary>

1. Tái hiện, khoanh vùng, kiểm tra giả thuyết, sửa kèm test. Không tái hiện được thì không biết đã sửa xong hay chưa.
2. Nơi lỗi nổ ra. Giá trị sai có thể đến từ một hàm gọi nó.
3. Chưa.
4. `test('isEven', () => { assert.equal(isEven(4), true); assert.equal(isEven(3), false); assert.equal(isEven(0), true); });`
5. Không, vì so địa chỉ. Dùng `deepEqual`.
6. Bản thường so bằng `==`, bỏ sót lỗi sai kiểu.
7. Thiếu `async` và `await`: test xong trước khi Promise có kết quả.
8. Đưa giờ vào làm tham số: `greeting(now)`.

</details>
