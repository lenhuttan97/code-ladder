# Quiz: Máy tính console

1. `Scanner` nằm ở gói nào? Dùng để đọc dữ liệu từ đâu?
2. `nextLine()` đọc gì? `line.split(" ")` với `"5 + 3"` cho mảng gì?
3. Dạng nhập của Calculator là gì? Cho một ví dụ hợp lệ.
4. Dự đoán output khi chạy `printf '8 / 2\nq\n' | java Calculator`.
5. Dự đoán output khi chạy `printf '8 / 0\nq\n' | java Calculator`.
6. Dự đoán output khi chạy `printf '2 ^ 3\nq\n' | java Calculator`.
7. Tìm lỗi:
   ```java
   double operator = sc.nextDouble();
   ```
   khi nhập `"+"`. Thông báo lỗi thực là gì, sửa như thế nào?
8. Vì sao `if (line == "q")` không thoát được khi nhập `"q"`? Phải viết sao để đúng?
9. Mảng lịch sử kích thước 5. Nhập 6 phép tính hợp lệ rồi `q`. Mảng lưu bao nhiêu kết quả? Tổng số phép tính là bao nhiêu?
10. (Trắc nghiệm) Khi nhập `"q"`, chương trình làm gì?
    A. Tiếp tục hỏi phép tính mới.
    B. Thoát vòng lặp, in lịch sử và số phép tính.
    C. Báo lỗi và dừng ngay lập tức.
11. (Trắc nghiệm) Toán tử nào KHÔNG được Calculator hỗ trợ?
    A. `+`
    B. `^`
    C. `-`

<details>
<summary>Đáp án gợi ý</summary>

1. `Scanner` nằm ở gói `java.util`; dùng để đọc dữ liệu từ `System.in` (bàn phím hoặc dữ liệu truyền qua ống `|`).
2. `nextLine()` đọc toàn bộ một dòng thành chuỗi `String`. `"5 + 3".split(" ")` cho mảng `{"5", "+", "3"}`.
3. Dạng `số phép_tính số` (ví dụ `5 + 3`).
4.
   ```
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 4.0
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: [4.0]
   Số phép tính đã thực hiện: 1
   ```
   Sai thường: quên dòng `q` cuối hoặc nghĩ chỉ in một dòng.
5.
   ```
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lỗi: chia cho 0
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: []
   Số phép tính đã thực hiện: 0
   ```
6.
   ```
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lỗi: phép toán không hỗ trợ
   Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: []
   Số phép tính đã thực hiện: 0
   ```
   (`^` chưa được Calculator cơ bản hỗ trợ; bài You Do 1 thêm nó vào `PowerCalculator`.)
7. `Exception in thread "main" java.util.InputMismatchException` (`"+"` không phải số). Sửa: đọc phép toán dưới dạng chuỗi (`tokens[1]` từ `split`, hoặc `sc.next()`).
8. `==` so sánh tham chiếu đối tượng; `line` từ `nextLine` là đối tượng khác `"q"`, nên không bao giờ bằng. Phải dùng `line.equals("q")` để so sánh nội dung.
9. Mảng lưu 5 kết quả (đầu tiên), ngừng lưu khi đầy; tổng số phép tính là 6 (đếm tất cả phép tính thành công, không chỉ phần lưu).
10. B.
11. B.

</details>
