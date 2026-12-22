# Quiz: Dạy lại một chủ đề Python

Trả lời mà không mở lại bài.

1. Kể sáu bước của khung bài giảng.
2. `def add(item, cart=[])`: list rỗng được tạo lúc nào? Được cất ở đâu?
3. Sửa hàm ở câu 2 và giải thích vì sao cách sửa có tác dụng.
4. `def log(message, at=datetime.now())` sai ở đâu? Lỗi này giống câu 2 ở điểm nào?
5. Dự đoán: `fs = [lambda: n for n in range(3)]; print(fs[0]())`. Giải thích cho người mới bằng một câu.
6. Vì sao dạy "đừng dùng list làm mặc định" là chưa đủ?
7. Người nghe đoán đúng kết quả ngay từ đầu. Điều đó nói gì về bài giảng?
8. Chọn một hiểu lầm về thread và viết câu hỏi "tình huống mới" cho nó.

<details><summary>Đáp án gợi ý</summary>

1. Đoán, chạy, ngạc nhiên, giải thích, sửa, tình huống mới.
2. Một lần, khi câu lệnh `def` chạy. Cất trong đối tượng hàm (`__defaults__`).
3. Mặc định `None`, tạo list trong thân hàm. Thân hàm chạy lại mỗi lần gọi nên mỗi lần có list mới.
4. Thời gian được tính một lần lúc định nghĩa, nên mọi dòng log có cùng giờ. Cùng cơ chế: mặc định chỉ được tính một lần.
5. In ra 2. Lambda nhớ tên `n`, và chỉ đọc giá trị khi được gọi, lúc vòng lặp đã xong.
6. Người nghe không nhận ra cùng cơ chế ở dạng khác, như `datetime.now()`.
7. Hiểu lầm đó không có ở người này; bài giảng chưa sửa được gì. Chọn chủ đề hoặc người nghe khác.
8. Ví dụ: "Bốn thread, mỗi thread chờ máy chủ 1 giây. Tổng cộng bao lâu? Còn nếu mỗi thread tính toán 1 giây thì sao?"

</details>
