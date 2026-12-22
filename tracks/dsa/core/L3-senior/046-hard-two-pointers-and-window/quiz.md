# Quiz: Hai con trỏ và cửa sổ (Hard)

Trả lời mà không mở lại bài.

1. Nước trên một cột cao tới đâu? Viết công thức.
2. Vách trái cao nhất là 3, vách phải cao nhất đã thấy là 5. Vì sao tính được ngay cột ở phía trái, dù chưa xem hết bên phải?
3. Chạy tay `trap([2, 0, 1, 3])`.
4. Trong deque của bài 239, vì sao xóa được các phần tử nhỏ hơn ở đuôi mãi mãi?
5. Phần tử ở đầu deque bị bỏ khi nào? Vì sao phải lưu chỉ số?
6. Bài 76: `need[c]` bằng -2 nghĩa là gì? Khi một chữ như vậy rời cửa sổ, `missing` có đổi không?
7. Đồng nghiệp dùng `set(t) <= set(window)` để kiểm tra cửa sổ. Cho một đầu vào làm lộ lỗi.
8. "Đoạn dài nhất có hiệu lớn nhất trừ nhỏ nhất không quá `limit`" cần những cấu trúc nào? Vì sao tổng chi phí vẫn là O(n)?

<details><summary>Đáp án gợi ý</summary>

1. `min(cao nhất bên trái, cao nhất bên phải)` trừ chiều cao cột.
2. Mức nước lấy số nhỏ hơn. Bên phải đã có ít nhất 5, nên dù thế nào vách trái 3 cũng quyết định.
3. Cột 0 giữ 2, cột 1 giữ 1, tổng 3.
4. Phần tử mới vừa lớn hơn vừa ở lại trong cửa sổ lâu hơn, nên phần tử cũ không bao giờ là lớn nhất nữa.
5. Khi chỉ số của nó nhỏ hơn mép trái cửa sổ. Giá trị không cho biết vị trí, nhất là khi có số trùng.
6. Đang thừa 2 chữ `c`. Không đổi, vì sau khi bớt một vẫn còn thừa.
7. `s = "abca"`, `t = "aa"`: `set` chấp nhận cửa sổ `"a"`.
8. Cửa sổ co giãn, một deque giảm dần và một deque tăng dần. Mỗi chỉ số vào và ra mỗi deque tối đa một lần.

</details>
