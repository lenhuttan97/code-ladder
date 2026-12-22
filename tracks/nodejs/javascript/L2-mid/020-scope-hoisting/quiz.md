# Quiz: Phạm vi và hoisting

Trả lời mà không mở lại bài.

1. Scope là gì? Kể ba loại đã học.
2. Đoán kết quả:

   ```js
   const x = 1;
   {
     const x = 2;
   }
   console.log(x);
   ```

3. Vì sao đoạn này chạy được, còn khi đổi `hello` thành hàm mũi tên gán cho `const` thì lỗi?

   ```js
   hello();
   function hello() { console.log('hi'); }
   ```

4. Điền chỗ trống: vùng từ đầu scope tới dòng khai báo `let` gọi là ____. Chạm vào biến trong vùng này gây ____.
5. Tìm lỗi và sửa:

   ```js
   if (score >= 5) {
     const result = 'đạt';
   }
   console.log(result);
   ```

6. Đoạn sau in gì? Nếu đổi `var` thành `let` thì sao?

   ```js
   console.log(a);
   var a = 5;
   ```

7. Bên ngoài có `const tax = 0.1`. Trong hàm, dòng đầu là `console.log(tax)`, dòng sau là `const tax = 0.08`. Kết quả?
8. Viết `total = 0` mà quên `let` thì xảy ra chuyện gì trong một file thường, và trong một module?

<details><summary>Đáp án gợi ý</summary>

1. Vùng code mà một tên có hiệu lực: khối, hàm, ngoài cùng của file.
2. `1`: biến trong khối là biến khác.
3. `function` được đăng ký cả thân hàm. `const` chưa có giá trị trước dòng khai báo.
4. Temporal dead zone; `ReferenceError`.
5. `result` chỉ sống trong khối `if`. Khai báo `let result = 'không đạt'` ở ngoài rồi gán lại bên trong.
6. `undefined`; với `let` thì `ReferenceError`.
7. `ReferenceError`: cả thân hàm coi `tax` là biến bên trong. Sai hay gặp: `0.1`.
8. File thường: tạo biến toàn cục. Module: `ReferenceError`.

</details>
