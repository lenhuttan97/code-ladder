# Quiz: Quy hoạch động (Hard)

Trả lời mà không mở lại bài.

1. Bài 312: vì sao hỏi "quả nổ cuối cùng" mà không hỏi "quả nổ đầu tiên"?
2. `best[left][right]` tính những quả nào? Hai biên có được nổ không?
3. Tính `max_coins([2, 3])` bằng tay.
4. Vì sao vòng ngoài phải là độ dài khoảng?
5. Bài 1547 lại hỏi nhát cắt đầu tiên. Khác bài 312 ở điểm nào?
6. Bài 10, mẫu `a*`: hai lựa chọn là gì? Viết trạng thái tiếp theo của mỗi lựa chọn.
7. Chuỗi rỗng có khớp mẫu `a*b*` không? Dòng nào trong code hay làm sai trường hợp này?
8. `*` ở bài 44 khác `*` ở bài 10 thế nào? Mẫu `a*` khớp `"abc"` ở bài nào?
9. Từ `matches(i, j)` cần `(i + 1, j)`, `(i, j + 2)`, `(i + 1, j + 1)`, suy ra chiều duyệt của bảng.

<details><summary>Đáp án gợi ý</summary>

1. Nổ đầu tiên làm hai nửa dính vào nhau. Nổ cuối cùng thì hàng xóm là hai biên cố định, hai nửa độc lập.
2. Các quả nằm hẳn bên trong. Hai biên chưa nổ.
3. Nổ 2 trước: 1×2×3 + 1×3×1 = 9. Nổ 3 trước: 2×3×1 + 2 = 8. Đáp án 9.
4. Khoảng dài cần các khoảng ngắn bên trong đã tính xong.
5. Cắt xong thì hai đoạn tự độc lập, nên quyết định đầu tiên đã đủ.
6. Bỏ cụm: `(i, j + 2)`. Dùng cho một chữ: `(i + 1, j)`, nếu chữ khớp.
7. Có. Sai khi trả `False` ngay lúc hết chuỗi.
8. Bài 44: `*` là một chuỗi bất kỳ. Bài 10: lặp chữ đứng trước. `a*` khớp `"abc"` ở bài 44.
9. Cả `i` và `j` đi từ cuối về đầu.

</details>
