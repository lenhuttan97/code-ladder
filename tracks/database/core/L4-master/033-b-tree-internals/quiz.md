# Quiz: Bên trong B-tree

Trả lời mà không mở lại bài.

1. Vì sao cơ sở dữ liệu đếm chi phí bằng số trang, không phải số hàng?
2. Trang trong và trang lá chứa những gì khác nhau?
3. Mỗi trang tối đa 4 khóa. Lá `[3, 5, 8, 9]` nhận thêm khóa 6. Viết hai lá sau khi tách (tách ở vị trí `5 // 2`) và khóa được báo lên cha.
4. Vì sao mọi lá của B-tree luôn ở cùng độ sâu?
5. Mỗi lá chứa 50 hàng, mỗi trang trong có 200 con. Bảng 2 triệu hàng cần mấy tầng?
6. Kể lại các bước đọc trang khi chạy `WHERE id BETWEEN 1000 AND 1200`.
7. Một đồng nghiệp nói: "B-tree thuần luôn gọn khi chèn khóa tăng dần." Thí nghiệm nào bác bỏ câu này, và SQLite làm gì để bảng vẫn gọn?
8. Bạn xóa 60% số hàng của một bảng nhưng file không nhỏ đi. Chuyện gì xảy ra với chỗ trống?
9. Đổi khóa chính từ số nguyên 8 byte sang chuỗi UUID 36 byte. Chiều cao cây và bộ nhớ đệm bị ảnh hưởng thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Đĩa và bộ nhớ đệm làm việc theo trang. Đọc một hàng hay cả trăm hàng trong cùng trang tốn một lần đọc như nhau.
2. Trang trong: khóa phân cách và con trỏ tới trang con. Trang lá: khóa thật đã sắp, kèm hàng hoặc địa chỉ hàng.
3. Tạm thời `[3, 5, 6, 8, 9]`, khóa phân cách 6. Lá trái `[3, 5]`, lá phải `[6, 8, 9]`. Sai thường gặp: bỏ 6 khỏi lá phải, làm mất dữ liệu.
4. Cây chỉ cao thêm khi gốc tách, và lúc đó mọi lá cùng xuống thêm một tầng.
5. 40 000 lá, 200 trang trong, 1 gốc: 3 tầng. Sai thường gặp: lấy log cơ số 2 ra khoảng 21.
6. Từ gốc xuống lá chứa 1000, đọc các khóa trong lá, sang lá kế bên cho tới khi gặp khóa lớn hơn 1200. Chỉ đi xuống một lần.
7. Cây nhỏ luôn tách ở giữa: khóa tăng dần để lại các lá vơi một nửa. SQLite xử lý riêng việc chèn ở cuối, để trang cũ đầy và mở trang mới.
8. Chỗ trống nằm lại trong các trang và được dùng cho lần chèn sau. Muốn thu nhỏ file phải dựng lại bảng.
9. Mỗi trang chứa ít khóa hơn, nên có nhiều trang hơn, cây có thể cao thêm và bộ nhớ đệm giữ được ít khóa hơn.

</details>
