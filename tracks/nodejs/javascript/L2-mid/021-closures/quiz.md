# Quiz: Closure

Trả lời mà không mở lại bài.

1. Giải thích closure trong hai câu, có dùng ví dụ của riêng bạn.
2. Đoán kết quả:

   ```js
   const a = createCounter();
   const b = createCounter();
   a(); a();
   console.log(a(), b());
   ```

3. Viết `createGreeter(greeting)` sao cho `createGreeter('Chào')('Lan')` trả về `'Chào Lan'`.
4. Đoán kết quả, và giải thích:

   ```js
   let rate = 2;
   const convert = (n) => n * rate;
   rate = 3;
   console.log(convert(10));
   ```

5. Vì sao `account.balance = 0` không làm đổi số dư trong ví dụ tài khoản?
6. Ba nút bấm được gắn hàm trong vòng `for (var i ...)` đều báo "nút 3". Vì sao? Sửa bằng một từ.
7. Hàm `getItems: () => items` làm lộ dữ liệu riêng thế nào? Sửa ra sao?
8. `memoize` có nên dùng cho hàm trả về giá vàng hiện tại không?

<details><summary>Đáp án gợi ý</summary>

1. Hàm cùng với các biến của scope sinh ra nó, vẫn dùng được sau khi hàm bên ngoài đã xong.
2. `3 1`.
3. `const createGreeter = (greeting) => (name) => `${greeting} ${name}`;`
4. `30`: closure nhớ biến `rate`, không nhớ giá trị cũ.
5. Nó tạo thuộc tính mới trên object, còn số dư nằm ở biến trong closure.
6. Cả ba hàm dùng chung một `i`, lúc bấm đã là 3. Đổi `var` thành `let`.
7. Trả về tham chiếu tới mảng thật nên người gọi sửa được. Trả về `[...items]`.
8. Không: kết quả thay đổi theo thời gian mà tham số không đổi.

</details>
