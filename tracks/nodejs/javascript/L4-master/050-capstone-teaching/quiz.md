# Quiz: Dạy closure và event loop

Trả lời mà không mở lại bài.

1. Đổi "Promise là gì?" thành một câu hỏi có đáp án nhìn thấy được.
2. Dự đoán thứ tự in: `log(1); setTimeout(() => log(2), 0); Promise.resolve().then(() => log(3)); log(4)`.
3. Sửa câu "timer chạy đúng giờ đã đặt" thành câu đúng mà vẫn dễ hiểu.
4. Vì sao hai bộ đếm tạo từ cùng một hàm lại đếm riêng?
5. Nếu biến `count` nằm ngoài `makeCounter` thì kết quả thay đổi thế nào?
6. Người nghe nói: "async làm code chạy song song." Dùng ví dụ nào để sửa?
7. Ví dụ của bạn in `waited 203.7 ms`. Vì sao nên đổi, và đổi thành gì?
8. Kể hai điều bạn chủ động bỏ qua khi dạy event loop cho người mới, và nói vì sao bỏ được.

<details><summary>Đáp án gợi ý</summary>

1. Ví dụ: "Vì sao dòng dưới `fetch` lại in ra trước dữ liệu?"
2. 1, 4, 3, 2.
3. "Timer chạy không sớm hơn giờ đã đặt; đang bận thì nó phải đợi."
4. Mỗi lần gọi tạo một biến mới, và hàm trả về giữ đường tới biến của lần gọi đó.
5. Mọi bộ đếm dùng chung một biến nên số tăng tiếp: 1 2 3 rồi 4.
6. Vòng lặp bận 200 ms làm timer 10 ms phải đợi: chỉ một đoạn code chạy tại một thời điểm.
7. Con số đổi mỗi lần chạy và làm người nghe lạc hướng. In "đợi ít nhất 200 ms: true".
8. Ví dụ các pha của libuv và `nextTick`: không cần để hiểu thứ tự trong ví dụ, và lời giảng không nói gì trái với chúng.

</details>
