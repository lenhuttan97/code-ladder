# Quiz: Tổng hợp toàn khóa

Trả lời mà không mở lại bài. Đây cũng là bài tự kiểm tra cuối khóa.

1. Cần thêm phần tử liên tục và luôn lấy ra phần tử nhỏ nhất. Dùng gì, chi phí mỗi thao tác?
2. Cần tra theo khóa **và** liệt kê các khóa trong một khoảng. Vì sao bảng băm không đủ?
3. Viết từ trí nhớ hàm tìm giá trị nhỏ nhất thỏa `is_ok` bằng tìm nhị phân.
4. Dijkstra hỏng với cạnh âm vì giả định nào bị phá?
5. Thuật toán Kahn phát hiện vòng bằng cách nào?
6. Mô tả ba động tác của quay lui. Quên động tác cuối thì kết quả hỏng thế nào?
7. Thiết kế cấu trúc: thêm số, và lấy trung vị bất cứ lúc nào. Ghép hai cấu trúc nào?
8. Giải thích cho người mới trong ba câu vì sao hai con trỏ được phép bỏ hẳn một số.
9. Trong Node.js, vì sao dùng `array.shift()` cho BFS trên đồ thị lớn là ý không hay?

<details><summary>Đáp án gợi ý</summary>

1. Heap; thêm và lấy ra đều O(log n), xem phần tử nhỏ nhất O(1).
2. Bảng băm không giữ thứ tự, nên phải duyệt mọi khóa. Dùng cây tìm kiếm cân bằng hoặc mảng đã sắp nếu ít thay đổi.
3. `while low < high: middle = (low + high) // 2; if is_ok(middle): high = middle; else: low = middle + 1; return low`.
4. Đỉnh lấy ra khỏi heap có giá nhỏ nhất và không thể giảm nữa. Cạnh âm khiến đường đi sau có thể rẻ hơn.
5. Các đỉnh trong vòng luôn còn đỉnh đứng trước chưa xong, nên không bao giờ vào hàng đợi. Số đỉnh trong thứ tự ít hơn tổng số đỉnh.
6. Chọn, đi tiếp, bỏ chọn. Quên bỏ chọn thì lựa chọn của nhánh này rò sang nhánh khác.
7. Hai heap: nửa nhỏ dùng heap lớn nhất, nửa lớn dùng heap nhỏ nhất, giữ kích thước lệch nhau nhiều nhất 1.
8. Mảng đã sắp. Số bên trái cộng với số lớn nhất còn lại mà vẫn thiếu, thì cộng với số nào khác cũng thiếu. Vậy nó không thể nằm trong đáp án.
9. `shift()` có thể phải dời cả mảng, mỗi lần O(n), làm BFS chậm thành O(n²). Giữ một chỉ số đầu hoặc tự cài queue.

</details>
