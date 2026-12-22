# Quiz: Vòng lặp sự kiện

Trả lời mà không mở lại bài.

1. Mô tả ba bước của vòng lặp sự kiện.
2. Xếp vào microtask hay macrotask: `.then`, `setTimeout`, phần sau `await`, callback đọc file, `queueMicrotask`.
3. Đoán thứ tự in:

   ```js
   setTimeout(() => console.log('A'), 0);
   Promise.resolve().then(() => console.log('B'));
   (async () => { console.log('C'); await null; console.log('D'); })();
   console.log('E');
   ```

4. Đặt `setTimeout(fn, 50)` rồi chạy một vòng lặp mất 200 ms. `fn` chạy lúc nào?
5. Một microtask cứ thêm microtask mới mãi. Timer có chạy được không?
6. Thêm `async` vào hàm nén ảnh mất 3 giây CPU có giúp server trả lời người khác không? Vì sao?
7. Có hai cách nhường: `await null` và `await new Promise((r) => setImmediate(r))`. Cách nào cho timer cơ hội chạy?

<details><summary>Đáp án gợi ý</summary>

1. Chạy hết code đồng bộ; chạy hết microtask; chạy một macrotask rồi quay lại dọn microtask.
2. Microtask: `.then`, sau `await`, `queueMicrotask`. Macrotask: `setTimeout`, đọc file.
3. `C E B D A`.
4. Sau khoảng 200 ms, khi vòng lặp xong.
5. Không: hàng microtask không bao giờ cạn.
6. Không: phần tính toán vẫn chiếm luồng duy nhất. Cần worker thread hoặc tiến trình khác.
7. `setImmediate`: nó là macrotask.

</details>
