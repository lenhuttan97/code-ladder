# Quiz: Thiết kế quy hoạch động

Trả lời mà không mở lại bài.

1. Khi nào top-down tính ít ô hơn hẳn bottom-up? Cho một ví dụ.
2. Ghi nhớ có giúp tránh tràn stack không? Vì sao?
3. Công thức `f[i][j]` dùng `f[i-1][j-1]` và `f[i-1][j]`. Nén còn một hàng thì duyệt `j` theo chiều nào nếu không dùng biến tạm?
4. Vì sao bản một hàng của LCS cần cất giá trị `diagonal`?
5. Túi 0/1, duyệt sức chứa từ nhỏ tới lớn. Kết quả sai kiểu gì?
6. Bạn cần in ra chính dãy con chung, không chỉ độ dài. Lựa chọn nào không dùng được?
7. Bài mua bán cổ phiếu có trạng thái `(ngày, giá đã mua)`. Vì sao bỏ được giá đã mua?
8. Kể thứ tự làm việc an toàn khi cần một bản DP nén bộ nhớ.

<details><summary>Đáp án gợi ý</summary>

1. Khi nhiều trạng thái không tới được, như LCS của hai chuỗi giống hệt nhau: chỉ đường chéo được thăm.
2. Không. Nó giảm số lần tính lại; lần đi xuống đầu tiên vẫn sâu như cũ.
3. Từ lớn xuống nhỏ, để `f[j-1]` vẫn là giá trị của hàng trước.
4. Khi tới cột `j`, `row[j-1]` đã bị ghi giá trị hàng mới, trong khi công thức cần giá trị cũ ở góc chéo.
5. Một món bị lấy nhiều lần, vì ô vừa cập nhật được đọc lại trong cùng vòng.
6. Bản chỉ giữ một hàng, vì không còn dữ liệu để lần ngược.
7. Trừ giá mua vào tiền lãi ngay lúc mua. Sau đó mọi lần mua chỉ khác nhau ở số lãi, nên giữ số lớn nhất.
8. Viết đủ bảng, test với vét cạn, nén, rồi so bản nén với bản đủ bảng trên dữ liệu ngẫu nhiên.

</details>
