# Quiz: Cây và trie (Hard)

Trả lời mà không mở lại bài.

1. Bài 124: mỗi nút trả gì cho cha, và ghi gì vào đáp án? Vì sao hai thứ khác nhau?
2. Cây gốc 1, con trái 2, con phải -5. Giá trị trả về ở gốc và đáp án là bao nhiêu?
3. Vì sao `best` không được bắt đầu từ 0?
4. `max(0, best_arm(...))` có ý nghĩa gì trên đường đi?
5. Dựng cây từ chuỗi `5,#,7,#,#`.
6. Hai cây khác nhau nào cho cùng dãy giá trị nếu không ghi dấu trống?
7. Khi dựng lại cây, vì sao không cần truyền chỉ số cho từng lời gọi?
8. Bài 212: trie giúp gì so với tìm riêng từng từ?
9. Sau khi khám phá một ô, quên trả chữ cũ về bảng thì sao?

<details><summary>Đáp án gợi ý</summary>

1. Trả tổng tốt nhất đi xuống một nhánh; ghi tổng qua nút dùng cả hai nhánh. Cha không thể nối vào đường đã rẽ đôi.
2. Trả về 3 và đáp án 3: nhánh -5 bị bỏ.
3. Cây toàn số âm phải trả số âm lớn nhất, vì đường cần ít nhất một nút.
4. Nhánh có tổng âm thì không đi vào; đường dừng tại nút.
5. Gốc 5, không có con trái, con phải 7 là lá.
6. Gốc 1 có con trái 2, và gốc 1 có con phải 2.
7. Các lời gọi dùng chung một iterator. Cây con trái đọc hết đúng phần của nó rồi dừng.
8. Các từ chung phần đầu dùng chung đường đi, và dừng ngay khi không còn từ nào khớp.
9. Ô đó coi như đã dùng mãi, nên các từ khác đi qua nó bị bỏ sót.

</details>
