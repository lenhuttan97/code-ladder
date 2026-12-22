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
