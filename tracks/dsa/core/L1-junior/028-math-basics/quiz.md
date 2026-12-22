# Quiz: Toán cơ bản

1. Tách 3705 bằng `%` và `//`: các chữ số ra theo thứ tự nào?
2. Vì sao dãy tổng bình phương chữ số chắc chắn lặp lại?
3. Dãy bắt đầu từ 7 là gì? 7 có hạnh phúc không?
4. Bài này giống phát hiện vòng trong danh sách liên kết ở điểm nào? "Nút" và "next" là gì?
5. `plus_one([8, 9, 9])` đi qua những bước nào?
6. Khi nào độ dài kết quả của `plus_one` tăng?
7. So bộ nhớ của `set` và nhanh/chậm trong bài 202.
8. **Tìm lỗi.** Bản JavaScript `n = n / 10` trong vòng tách chữ số. Chuyện gì xảy ra với 25?
9. **Tìm lỗi.** Cộng hai mảng chữ số: `[5] + [7]` trả về `[2]`. Thiếu gì?
10. `-121` có đối xứng không? Kiểm tra sớm bằng điều kiện nào?

<details>
<summary>Đáp án gợi ý</summary>

1. 5, 0, 7, 3.
2. Các giá trị bị chặn (dưới 243 với số vài chữ số) nên phải gặp lại; và từ một số luôn ra đúng một số kế.
3. 7, 49, 97, 130, 10, 1. Có.
4. Mỗi số là một nút; `next_number` là mũi tên. Tới 1 là điểm lặp tại chính nó.
5. 9 → 0, 9 → 0, 8 → 9: `[9, 0, 0]`.
6. Khi mọi chữ số đều là 9.
7. `set` O(số giá trị đã gặp); nhanh/chậm O(1).
8. Thành 2.5, 0.25, ...: chữ số sai và lặp rất nhiều lần. Dùng `Math.floor`.
9. Chữ số nhớ cuối cùng: phải là `[1, 2]`.
10. Không, vì dấu trừ chỉ ở đầu. `if n < 0: return False`.

</details>
