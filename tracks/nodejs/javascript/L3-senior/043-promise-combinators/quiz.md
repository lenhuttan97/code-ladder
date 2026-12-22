# Quiz: Nhiều Promise cùng lúc

Trả lời mà không mở lại bài.

1. Khi nào một Promise bắt đầu chạy: lúc tạo hay lúc `await`?
2. Ba việc mất 1, 2, 3 giây. Tổng thời gian khi `await` lần lượt, và khi dùng `Promise.all`?
3. `Promise.any` khác `Promise.race` thế nào khi việc đầu tiên bị lỗi?
4. Mỗi phần tử của kết quả `allSettled` có dạng gì?
5. `Promise.all` bị lỗi. Các việc còn lại ra sao? Hậu quả có thể gặp?
6. Viết lệnh `fetch(url)` tự bỏ cuộc sau 3 giây.
7. Một hàm nhận `signal` nhưng không dùng tới. Gọi `abort()` thì có gì xảy ra?
8. Cần tải 5000 ảnh. Vì sao `Promise.all(urls.map(fetch))` không ổn? Làm thế nào?
9. Khi nào `await` trong vòng lặp là đúng?

<details><summary>Đáp án gợi ý</summary>

1. Lúc tạo. `await` chỉ chờ.
2. 6 giây; khoảng 3 giây.
3. `any` bỏ qua lỗi và chờ việc thành công đầu tiên. `race` trả lỗi ngay.
4. `{ status: 'fulfilled', value }` hoặc `{ status: 'rejected', reason }`.
5. Vẫn chạy tới cùng; có thể vẫn ghi dữ liệu dù người dùng thấy lỗi.
6. `fetch(url, { signal: AbortSignal.timeout(3000) })`.
7. Không có gì: công việc phải tự lắng nghe tín hiệu.
8. Mở quá nhiều kết nối cùng lúc. Giới hạn, ví dụ 10 việc mỗi lúc.
9. Khi việc sau cần kết quả của việc trước, hoặc phải đúng thứ tự.

</details>
