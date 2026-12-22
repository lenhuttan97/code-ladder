# Quiz: Cửa sổ trượt nâng cao

Trả lời mà không mở lại bài.

1. Vì sao khung cửa sổ co giãn là O(n) dù có `while` trong `for`?
2. Bài 424: viết điều kiện hợp lệ của cửa sổ và giải thích từng thành phần.
3. Cửa sổ cố định dài `size`, phần tử mới có chỉ số `right`. Phần tử rời đi có chỉ số nào?
4. Tìm đoạn dài nhất và tìm đoạn ngắn nhất khác nhau ở đâu trong vòng `while`?
5. Vì sao "đoạn ngắn nhất có tổng ≥ target" hỏng khi mảng có số âm? Cho một ví dụ.
6. Đoán kết quả của `character_replacement("abab", 1)`.
7. Đoạn sau đếm số ký tự khác nhau trong cửa sổ. Tìm lỗi:

   ```python
   counts[s[left]] -= 1
   left += 1
   distinct = len(counts)
   ```

8. Đề hỏi: "chuỗi con liền nhau dài nhất có **đúng** 3 nguyên âm". Đây là cửa sổ loại nào, và cần đếm gì?

<details><summary>Đáp án gợi ý</summary>

1. `left` và `right` đều chỉ tăng, mỗi con trỏ tối đa `n` bước.
2. `độ dài - tần suất lớn nhất <= k`: giữ chữ phổ biến nhất, đổi phần còn lại.
3. `right - size`. Sai hay gặp: `right - size + 1`, đó là phần tử đầu của cửa sổ mới.
4. Dài nhất: co khi không hợp lệ, ghi đáp án sau `while`. Ngắn nhất: co khi hợp lệ, ghi trong `while`.
5. Bỏ một số có thể làm tổng tăng, nên không biết khi nào phải dừng co. `[5, -4, 6]`, target 6.
6. `3` (`aba` thành `aaa`).
7. Ký tự có số đếm 0 vẫn nằm trong `counts`. Phải xóa khi về 0.
8. Co giãn; đếm số nguyên âm, co khi vượt quá 3, chỉ cập nhật đáp án khi số đếm bằng 3.

</details>
