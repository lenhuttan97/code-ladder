# Quiz: Mảng và băm nâng cao

Trả lời mà không mở lại bài.

1. Một khóa dùng để gom nhóm phải thỏa hai điều kiện nào?
2. Gom các từ có cùng **tập** chữ cái (`"aab"` và `"ab"` cùng nhóm). Khóa là gì?
3. Vì sao `top_k_frequent` không cần sắp xếp? Mảng `buckets` cần bao nhiêu ô?
4. Với `nums = [1, 2, 3, 4]`, viết `result` sau lượt từ trái và sau lượt từ phải của bài 238.
5. Cách "lấy tích tất cả rồi chia cho `nums[i]`" hỏng với đầu vào nào?
6. Giải thích vì sao `longest_consecutive` là O(n) dù có `while` trong `for`.
7. Bỏ dòng kiểm tra đầu dãy thì kết quả có sai không? Điều gì thay đổi?
8. Mã hóa `["ab", "", "c#"]` theo cách độ dài kèm `#`. Vì sao dấu `#` trong dữ liệu không gây nhầm?
9. Tìm lỗi: `groups[sorted(word)].append(word)`.

<details><summary>Đáp án gợi ý</summary>

1. Cùng nhóm thì cùng khóa; khác nhóm thì khác khóa.
2. `"".join(sorted(set(word)))` hoặc `frozenset(word)`.
3. Tần suất nằm trong 1 tới `n`, nên dùng làm chỉ số. Cần `n + 1` ô, vì có thể có phần tử xuất hiện cả
   `n` lần. Sai hay gặp: `n` ô.
4. `[1, 1, 2, 6]`, rồi `[24, 12, 8, 6]`.
5. Có số 0: chia cho 0, và nếu có đúng một số 0 thì kết quả ở ô đó khác 0.
6. `while` chỉ bắt đầu ở đầu dãy, mỗi số thuộc một dãy, nên tổng số bước của mọi vòng `while` không quá
   `n`.
7. Kết quả vẫn đúng, thời gian thành O(n²) khi có dãy dài.
8. `2#ab0#2#c#`. Khi giải mã, ta đọc đúng số ký tự đã ghi rồi nhảy qua, không tìm `#` trong phần nội dung.
9. `sorted` trả về `list`, không băm được. Đổi thành `"".join(sorted(word))` hoặc `tuple`.

</details>
