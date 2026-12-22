# Quiz: Cửa sổ trượt

1. Từ khóa nào trong đề gợi ý cửa sổ trượt?
2. Khác gì với hai con trỏ ở bài 019?
3. Có `while` trong `for`, vì sao vẫn O(n)?
4. Theo dõi `longest_unique("abba")`: ghi cửa sổ sau mỗi ký tự.
5. Vì sao `max(prices) - min(prices)` không giải được bài 121?
6. **Đoán output.** `max_profit([3, 8, 1, 4])`.
7. **Tìm lỗi.** Bài tìm đoạn ngắn nhất luôn trả về độ dài quá lớn. Câu lệnh cập nhật có thể đặt sai ở đâu?
8. **Tìm lỗi.** Dùng cửa sổ trượt cho "đoạn ngắn nhất có tổng ít nhất `target`" với mảng có số âm. Cho ví dụ hỏng.
9. Tổng lớn nhất của `k` phần tử liên tiếp: khi trượt một ô, làm mấy phép tính, bất kể `k`?
10. Phát biểu tính chất mà điều kiện phải có để khuôn co giãn đúng.

<details>
<summary>Đáp án gợi ý</summary>

1. "Đoạn con liên tiếp", "chuỗi con", kèm dài nhất, ngắn nhất, tổng.
2. Cùng chiều, quan tâm phần **giữa** hai con trỏ.
3. `left` chỉ tăng, tổng cộng tối đa n lần.
4. `a`, `ab`, `b`, `ba`. Dài nhất 2.
5. Có thể phải bán trước khi mua.
6. `5` (mua 3 bán 8).
7. Nằm sau `while` thay vì bên trong: lúc đó cửa sổ đã hết thỏa điều kiện.
8. `[5, -10, 7]`, `target = 7`: tổng chạy 5, -5, 2 không bao giờ đạt nên trả về 0, trong khi `[7]` dài 1 là đáp án.
9. Hai: cộng phần tử vào, trừ phần tử ra.
10. Đoạn đã vi phạm thì mọi đoạn chứa nó cũng vi phạm.

</details>
