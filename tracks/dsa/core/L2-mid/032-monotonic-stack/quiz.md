# Quiz: Stack đơn điệu

Trả lời mà không mở lại bài.

1. Stack trong bài 739 chứa những ngày nào? Vì sao nhiệt độ trong đó giảm dần từ đáy lên đỉnh?
2. Chứng minh thuật toán là O(n) dù có vòng `while` bên trong.
3. Chạy tay `daily_temperatures([25, 24, 24, 26])`, ghi stack sau mỗi bước.
4. Khi hết mảng mà stack còn phần tử, chúng có ý nghĩa gì?
5. Cần "phần tử **nhỏ hơn** kế tiếp bên phải". Stack giữ thứ tự nào, lấy ra khi nào?
6. Vì sao lưu chỉ số tốt hơn lưu giá trị?
7. Bài Car Fleet: vì sao phải xét từ xe gần đích nhất?
8. Đổi `while` thành `if` trong `next_greater`. Cho một đầu vào làm lộ lỗi.

<details><summary>Đáp án gợi ý</summary>

1. Các ngày chưa gặp ngày ấm hơn. Ngày lạnh hơn ngày mới đã bị lấy ra trước khi ngày mới vào.
2. Mỗi chỉ số được thêm đúng một lần, lấy ra tối đa một lần: tổng không quá `2n`.
3. `[0]`, `[0, 1]`, `[0, 1, 2]`, `[3]`. Kết quả `[3, 2, 1, 0]`. Ngày 2 không lấy ngày 1 ra, vì 24 không ấm
   hơn 24.
4. Không có phần tử lớn hơn nào phía sau; giữ giá trị mặc định.
5. Tăng dần từ đáy lên đỉnh; lấy ra khi đỉnh lớn hơn phần tử mới.
6. Từ chỉ số suy ra giá trị và khoảng cách, và không nhầm khi có giá trị trùng.
7. Xe trước quyết định tốc độ của xe sau; xe gần đích nhất không bị ai cản.
8. `[2, 1, 3]`: chỉ số 1 được trả lời, chỉ số 0 vẫn là -1.

</details>
