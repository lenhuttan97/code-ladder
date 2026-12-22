# Quiz: this

Trả lời mà không mở lại bài.

1. Muốn biết `this` của một hàm thường là gì, nhìn vào đâu?
2. Đoán kết quả của hai dòng cuối (strict mode):

   ```js
   const car = { brand: 'VF', show() { return this.brand; } };
   const bike = { brand: 'Giant', show: car.show };
   console.log(bike.show());
   const f = car.show;
   f();
   ```

3. `call`, `apply` và `bind` khác nhau thế nào?
4. Vì sao `button.onClick(user.save)` làm mất `this`? Nêu hai cách sửa.
5. Trong phương thức, `items.map(function (x) { return this.rate * x; })` báo lỗi. Sửa bằng cách ngắn nhất.
6. Object sau in gì khi gọi `timer.show()`? Vì sao?

   ```js
   const timer = { seconds: 5, show: () => console.log(this.seconds) };
   ```

7. Hàm trả về từ `fn.bind(a)` được gọi bằng `.call(b)`. `this` là `a` hay `b`?
8. Dùng `apply` để gọi `Math.max` với `[3, 9, 4]`. Ngày nay viết gọn hơn thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Chỗ gọi, không phải chỗ viết hàm.
2. `Giant`; dòng cuối ném `TypeError` vì `this` là `undefined`.
3. `call` và `apply` gọi ngay (tham số rời, tham số trong mảng). `bind` trả về hàm mới.
4. Chỉ truyền hàm, không kèm object. `() => user.save()` hoặc `user.save.bind(user)`.
5. Đổi sang hàm mũi tên: `items.map((x) => this.rate * x)`.
6. `undefined`: hàm mũi tên lấy `this` của file, không phải `timer`.
7. `a`.
8. `Math.max.apply(null, [3, 9, 4])`; viết `Math.max(...[3, 9, 4])`.

</details>
