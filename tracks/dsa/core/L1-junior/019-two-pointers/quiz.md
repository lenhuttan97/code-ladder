# Quiz: Hai con trỏ

1. Dấu hiệu nào trong đề gợi ý hai con trỏ?
2. Tổng nhỏ hơn `target`: vì sao được phép bỏ hẳn phần tử `left`?
3. Vì sao cách này sai khi mảng chưa sắp?
4. So bảng băm và hai con trỏ cho Two Sum: thời gian, bộ nhớ, điều kiện.
5. Theo dõi `left`, `right` với `[1, 2, 5, 8, 11]`, `target = 13`.
6. `is_palindrome("a.")` cho gì? Con trỏ nào dời?
7. **Tìm lỗi.** Trả về `[2, 2]` cho `[1, 3]`, `target = 6`. Sửa ký tự nào?
8. Vì sao vòng `while` có ba nhánh vẫn chỉ O(n)?
9. Mảng chưa sắp, cần **chỉ số gốc** của cặp. Có nên sắp rồi dùng hai con trỏ không?
10. Đếm số cặp có tổng nhỏ hơn `target` trong mảng tăng dần: khi `a[left] + a[right] < target`, cộng thêm bao nhiêu cặp một lúc?

<details>
<summary>Đáp án gợi ý</summary>

1. Mảng đã sắp và tìm cặp; đối xứng; làm tại chỗ với O(1) bộ nhớ.
2. Nó đang ghép với số lớn nhất còn lại mà vẫn thiếu.
3. "Số lớn nhất còn lại" không chắc nằm ở `right`.
4. Bảng băm: O(n), O(n), không cần sắp. Hai con trỏ: O(n), O(1), cần sắp.
5. (0,4): 12 thiếu → (1,4): 13 đúng. Trả về `[2, 5]`.
6. `True`. `right` dời qua dấu chấm.
7. `<=` thành `<`.
8. Mỗi vòng thu hẹp khoảng ít nhất một ô.
9. Không tiện: sắp làm mất chỉ số gốc và tốn O(n log n). Dùng bảng băm.
10. `right - left`: mọi phần tử giữa ghép với `left` đều nhỏ hơn.

</details>
