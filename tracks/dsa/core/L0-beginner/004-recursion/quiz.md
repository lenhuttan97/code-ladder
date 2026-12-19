# Quiz: Đệ quy

1. Đệ quy là gì? Nói bằng một câu.
2. Hai phần bắt buộc của mọi hàm đệ quy là gì? Mỗi phần làm gì?
3. Trong ví dụ "Tôi đứng thứ mấy?", ai là trường hợp cơ sở? Vì sao mỗi lần hỏi
   thì bài toán nhỏ đi?
4. Khi gọi `tong(4)`, call stack cao nhất có mấy hộp? Các hộp có dùng chung biến
   `n` không?
5. Hàm sau có vấn đề gì khi gọi `dem(5)`?

   ```
   dem(n):
       nếu n = 0:  trả về 0
       ngược lại:  trả về 1 + dem(n - 2)
   ```

6. Viết bằng lời hàm đệ quy `luyThua(a, n)` tính `a` mũ `n` (`n ≥ 0`). Đâu là
   trường hợp cơ sở?
7. Vẽ call stack khi gọi `luyThua(2, 3)`. Lúc cao nhất có mấy hộp? Mỗi hộp trả
   về số mấy?
8. Theo định nghĩa `fib` trong bài, `fib(6)` tốn bao nhiêu lần gọi? `fib(3)` bị
   tính mấy lần?
9. Đệ quy có làm chương trình nhanh hơn vòng lặp không? Vậy khi nào nên dùng?
10. Python báo `RecursionError`, Java báo `StackOverflowError`. Hai lỗi này nói
    lên chuyện gì xảy ra với call stack?
11. Làm sao để `fib` hết tính lại việc cũ? Dùng cấu trúc dữ liệu nào ở bài trước?

<details>
<summary>Đáp án gợi ý</summary>

1. Một hàm tự gọi chính nó để giải phiên bản nhỏ hơn của cùng bài toán.
2. Trường hợp cơ sở: bài đủ nhỏ, trả lời ngay, không gọi lại, nên hàm dừng.
   Trường hợp đệ quy: gọi lại chính hàm với bài nhỏ hơn rồi dùng kết quả.
3. Người đứng đầu hàng: biết ngay mình thứ 1, không cần hỏi ai. Mỗi lần hỏi
   người phía trước, phần hàng còn phải xét ngắn đi một người.
4. 4 hộp: `tong(4)`, `tong(3)`, `tong(2)`, `tong(1)`. Không: mỗi hộp giữ `n` riêng
   (4, 3, 2, 1).
5. Với `n` lẻ, `n - 2` nhảy 5, 3, 1, −1, −3… và trượt qua điểm dừng `n = 0`.
   Hàm gọi mãi tới khi tràn stack. Bước đệ quy phải chắc chắn chạm trường hợp
   cơ sở (ví dụ thêm điểm dừng cho `n = 1`, hoặc giảm 1 mỗi lần).
6. `nếu n = 0: trả về 1; ngược lại: trả về a × luyThua(a, n - 1)`. Trường hợp
   cơ sở: `n = 0` (mũ 0 bằng 1).
7. Stack cao nhất 4 hộp: `luyThua(2,3)`, `luyThua(2,2)`, `luyThua(2,1)`,
   `luyThua(2,0)`. Trả ngược lên: `luyThua(2,0)` = 1, `(2,1)` = 2, `(2,2)` = 4,
   `(2,3)` = 8.
8. 15 lần gọi. `fib(3)` bị tính 3 lần (`fib(2)` 5 lần, `fib(1)` 3 lần).
9. Không; thường còn chậm hơn một chút và tốn bộ nhớ call stack. Dùng khi bài
   toán có cấu trúc lồng nhau (cây, thư mục, chia đôi bài) và đệ quy làm lời giải
   dễ hiểu hơn.
10. Các lần gọi lồng nhau quá nhiều (thường do thiếu hoặc trượt điểm dừng), mỗi
    lần `push` một hộp, tới khi call stack hết chỗ.
11. Nhớ kết quả đã tính vào bảng băm (map `n → fib(n)`, bài 003). Trước khi tính,
    tra bảng; có rồi thì trả luôn.

</details>
