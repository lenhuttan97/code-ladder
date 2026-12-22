# Quiz: Hai con trỏ nâng cao

Trả lời mà không mở lại bài.

1. Vì sao 3Sum giảm được từ O(n³) xuống O(n²)?
2. Trong bài Container, vách trái cao 3, vách phải cao 8. Dời bên nào? Chứng minh bằng một hai câu.
3. Trong 3Sum, thay `nums[i] == nums[i - 1]` bằng `nums[i] == nums[i + 1]` thì mất bộ nào với
   `[-1, -1, 2]`?
4. Khi đếm cặp có tổng nhỏ hơn `target`, vì sao cộng `right - left` chứ không phải 1?
5. Hai con trỏ đối đầu có dùng được cho "tìm hai số có tổng bằng target" trên mảng **chưa** sắp không? Vì
   sao bài Container thì được?
6. Đoán kết quả của `three_sum([-1, 0, 1, 2, -1, -4])`.
7. Bạn cần trả về **chỉ số** ban đầu của ba số. Sắp xếp gây ra vấn đề gì? Nêu một cách xử lý.
8. Vì sao có thể dừng ngay khi `first > 0`?

<details><summary>Đáp án gợi ý</summary>

1. Cố định một số (n cách), tìm hai số còn lại bằng hai con trỏ trong O(n).
2. Dời trái. Giữ vách 3 thì mọi cặp còn lại đều hẹp hơn và cao tối đa 3, nên không thể hơn.
3. Mất `[-1, -1, 2]`: số -1 đầu tiên bị bỏ qua trước khi ghép.
4. `left` ghép với mọi vị trí từ `left + 1` tới `right` đều có tổng nhỏ hơn hoặc bằng tổng đang xét.
5. Không: tổng nhỏ quá thì không biết dời bên nào. Bài Container có lập luận riêng dựa trên khoảng cách.
6. `[[-1, -1, 2], [-1, 0, 1]]`.
7. Mất vị trí gốc. Sắp danh sách các cặp `(giá trị, chỉ số)`.
8. Các số sau đều lớn hơn hoặc bằng `first`, nên tổng chắc chắn dương.

</details>
