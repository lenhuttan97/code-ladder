# Quiz: Callback

Trả lời mà không mở lại bài.

1. Đoán thứ tự in:

   ```js
   console.log('A');
   setTimeout(() => console.log('B'), 0);
   console.log('C');
   ```

2. Vì sao hàm gọi mạng không thể `return` dữ liệu theo cách thường?
3. Viết callback xử lý kết quả của `readFile(path, callback)`: có lỗi thì in lỗi, không thì in nội dung.
4. Hàm báo cả lỗi lẫn thành công cho một yêu cầu. Nguyên nhân thường gặp?
5. Khác nhau giữa `setTimeout(save, 100)` và `setTimeout(save(), 100)`?
6. Nêu ba vấn đề của callback lồng nhau.
7. Vì sao `try { fetchUser(1, cb) } catch {}` không bắt được lỗi mạng?
8. Đoạn sau in gì, vì sao?

   ```js
   let user;
   fetchUser(1, (error, result) => { user = result; });
   console.log(user);
   ```

<details><summary>Đáp án gợi ý</summary>

1. `A C B`: callback chỉ chạy khi code hiện tại đã xong, dù chờ 0 ms.
2. Hàm trở về trước khi có dữ liệu.
3. `(error, data) => { if (error) { console.error(error); return; } console.log(data); }`
4. Thiếu `return` sau `callback(error)`.
5. Cái đầu đưa hàm để chạy sau; cái sau chạy `save` ngay và đưa kết quả của nó.
6. Lồng sâu khó đọc; kiểm tra lỗi lặp lại ở mỗi tầng; khó chạy song song rồi gom kết quả.
7. Lỗi xảy ra sau khi khối `try` đã xong; nó được đưa vào tham số `error`.
8. `undefined`: dòng in chạy trước callback.

</details>
