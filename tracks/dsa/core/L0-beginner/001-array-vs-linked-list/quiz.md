# Quiz: Mảng và danh sách liên kết

1. Mảng cất các phần tử trong bộ nhớ như thế nào? Danh sách liên kết thì sao?
2. Mảng bắt đầu ở địa chỉ 200, mỗi phần tử chiếm một ô. Phần tử chỉ số 6 nằm ở
   địa chỉ nào? Vì sao đọc nó chỉ tốn `O(1)`?
3. Vì sao chèn một phần tử vào đầu mảng `n` phần tử tốn `O(n)`?
4. Một "nút" của danh sách liên kết gồm những gì? `head` là gì?
5. Vì sao muốn đọc phần tử thứ `i` của danh sách liên kết phải tốn `O(n)`?
6. Khi chèn `C` vào giữa `B` và `D` trong danh sách liên kết, phải làm hai bước
   theo thứ tự nào? Làm ngược thứ tự thì chuyện gì xảy ra?
7. Chọn mảng hay danh sách liên kết, và giải thích:
   a. Bảng điểm 40 học sinh, hay hỏi "điểm của bạn số 17".
   b. Trình soạn nhạc liên tục chèn/xóa nốt tại chỗ con trỏ.
   c. Lịch sử duyệt web: trang mới luôn thêm lên đầu, chỉ xem lần lượt.
8. "Danh sách liên kết chèn ở đâu cũng `O(1)`." Câu này đúng khi nào, sai khi
   nào?
9. `list` của Python là mảng động. Vì sao thêm vào cuối
   thường nhanh, dù mảng đôi khi phải "dọn nhà"?
10. Cả hai cấu trúc đều duyệt hết trong `O(n)`. Vì sao trên thực tế duyệt mảng
    thường nhanh hơn?

<details>
<summary>Đáp án gợi ý</summary>

1. Mảng: các phần tử nằm ở những ô liền nhau. Danh sách liên kết: các phần tử
   nằm ở ô bất kỳ; mỗi nút giữ địa chỉ của nút tiếp theo.
2. `200 + 6 = 206`. Chỉ cần một phép cộng từ địa chỉ đầu, không phụ thuộc số
   phần tử, nên `O(1)`.
3. Phải dời cả `n` phần tử sang phải một ô để lấy chỗ cho phần tử mới.
4. Nút gồm giá trị và địa chỉ của nút tiếp theo. `head` là địa chỉ nút đầu
   tiên; nắm được `head` là đi được cả danh sách.
5. Các nút nằm rải rác, không tính được địa chỉ nút thứ `i`. Phải đi từ `head`
   qua từng nút; xấu nhất `n` bước.
6. Bước 1: cho giấy của `C` trỏ tới `D`. Bước 2: sửa giấy của `B` trỏ tới `C`.
   Làm ngược thì địa chỉ của `D` bị ghi đè trước khi kịp lưu, phần từ `D` trở đi
   bị mất.
7. a. Mảng: đọc theo chỉ số `O(1)`, danh sách ít thay đổi.
   b. Danh sách liên kết: chèn/xóa tại chỗ đang đứng `O(1)`, mảng phải dời `O(n)`.
   c. Danh sách liên kết: thêm lên đầu `O(1)` (sửa `head`), chỉ cần đọc lần lượt.
8. Đúng khi đã đứng sẵn ở nút cần chèn (hoặc chèn ở đầu). Sai khi phải đi tìm
   vị trí trước: đi tới đó tốn `O(n)`.
9. Khi hết chỗ, mảng động xin dãy mới rộng hơn hẳn chứ không chỉ thêm một ô,
   nên việc dọn nhà (`O(n)`) hiếm khi xảy ra; phần lớn các lần thêm vào cuối
   chỉ là ghi vào ô trống kế tiếp.
10. Máy tính đọc các ô nằm sát nhau nhanh hơn nhảy lung tung trong bộ nhớ. Mảng
    nằm liền nhau; các nút danh sách liên kết nằm rải rác. Big-O bỏ qua khác biệt
    hằng số này.

</details>
