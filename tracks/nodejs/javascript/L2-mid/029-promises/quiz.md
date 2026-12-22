# Quiz: Promise

Trả lời mà không mở lại bài.

1. Kể ba trạng thái. Promise đã `fulfilled` có thể thành `rejected` không?
2. `.then(fn)` trả về gì? Kết quả ra sao khi `fn` trả về một Promise khác?
3. Đoán kết quả:

   ```js
   Promise.resolve(1)
     .then((n) => n + 1)
     .then((n) => { n * 10; })
     .then((n) => console.log(n));
   ```

4. Đoán những gì được in:

   ```js
   Promise.reject(new Error('x'))
     .then(() => console.log('A'))
     .catch(() => console.log('B'))
     .then(() => console.log('C'));
   ```

5. Trang chủ tải 5 khối độc lập; một khối lỗi vẫn hiện các khối còn lại. Dùng hàm gom nào?
6. Đặt hàng cần cả tồn kho lẫn giá. Dùng hàm gom nào?
7. Viết hàm `wait(ms)` trả về Promise.
8. Bạn lưu `const p = fetchUser(1)` rồi `.then` nó ba lần. Yêu cầu mạng được gửi mấy lần?

<details><summary>Đáp án gợi ý</summary>

1. `pending`, `fulfilled`, `rejected`. Không, chỉ đổi một lần.
2. Một Promise mới. Nó chờ Promise kia và lấy kết quả của nó.
3. `undefined`: hàm có `{ }` mà không `return`. Sai hay gặp: `20`.
4. `B`, `C`.
5. `Promise.allSettled`.
6. `Promise.all`.
7. `const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));`
8. Một lần: yêu cầu được gửi khi gọi `fetchUser`.

</details>
