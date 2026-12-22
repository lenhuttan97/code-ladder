# Quiz: Prototype

Trả lời mà không mở lại bài.

1. JavaScript làm gì khi đọc `obj.color` mà `obj` không có `color`?
2. Đoán kết quả:

   ```js
   const a = { x: 1 };
   const b = Object.create(a);
   b.x = 5;
   console.log(a.x, b.x);
   delete b.x;
   console.log(b.x);
   ```

3. `[].map` nằm ở đâu? Vì sao không nằm trong từng mảng?
4. Kể bốn việc mà `new` làm.
5. Phân biệt `Product.prototype` với `Object.getPrototypeOf(product)`.
6. Mọi giỏ hàng tạo ra đều có chung danh sách món. Tìm nguyên nhân:

   ```js
   function Cart() {}
   Cart.prototype.items = [];
   ```

7. `'name' in user` và `Object.hasOwn(user, 'name')` khác nhau khi nào?
8. Vì sao không nên viết `Array.prototype.last = function () { ... }`?

<details><summary>Đáp án gợi ý</summary>

1. Hỏi prototype của `obj`, rồi prototype kế tiếp, tới `null` thì trả về `undefined`.
2. `1 5`, rồi `1`.
3. Ở `Array.prototype`, để mọi mảng dùng chung một hàm.
4. Tạo object; nối prototype; chạy hàm với `this` là object đó; trả về object.
5. Với `product = new Product()`, chúng là cùng một object. Tên đầu là nơi hàm khởi tạo khai báo phương thức.
6. Một mảng duy nhất nằm trên prototype. Viết `this.items = []` trong hàm khởi tạo.
7. Khi `name` được kế thừa: `in` là `true`, `hasOwn` là `false`.
8. Nó đổi mọi mảng trong chương trình, có thể đụng thư viện khác hoặc tính năng tương lai của ngôn ngữ.

</details>
