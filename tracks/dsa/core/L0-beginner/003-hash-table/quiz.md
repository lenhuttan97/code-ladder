# Quiz: Bảng băm

1. Bảng băm gồm hai thành phần nào? Mỗi thành phần làm gì?
2. Vì sao tìm theo khóa trong bảng băm nhanh hơn tìm trong danh sách đã xếp vần?
3. Hàm băm tốt cần ba tính chất nào? Thiếu tính "nhất quán" thì chuyện gì xảy ra?
4. Va chạm là gì? Vì sao không thể tránh hoàn toàn?
5. So sánh nối chuỗi và địa chỉ mở: mỗi cách cất món bị va chạm ở đâu?
6. Dùng hàm băm đồ chơi (cộng số thứ tự chữ cái, a = 1 … z = 26, chia 10 lấy
   dư): tính ngăn cho `mai` và `khoa`. Mỗi tên va chạm với tên nào trong bảng
   (`chi` 0, `tu` 1, `binh` 3, `hoa` 4, `lan` 7, `nam` 8)?
7. Vẽ bảng sau khi thêm `huy`, `mai`, `khoa` bằng nối chuỗi.
8. Hệ số tải là gì? Bảng 8 ngăn đang cất 6 món thì hệ số tải bao nhiêu? Với
   ngưỡng 0,75, đã phải nới rộng chưa?
9. Vì sao khi nới rộng phải băm lại mọi món, không chép nguyên vị trí cũ sang?
10. Bảng băm tìm trung bình bao nhiêu, xấu nhất bao nhiêu? Trường hợp xấu nhất
    xảy ra khi nào?
11. Chọn map hay set: (a) đếm số lần mỗi từ xuất hiện; (b) soát vé, mỗi mã chỉ
    vào một lần; (c) tra nghĩa từ tiếng Anh.
12. Vì sao trong địa chỉ mở không được xóa trắng một ngăn?

<details>
<summary>Đáp án gợi ý</summary>

1. Hàm băm biến khóa thành số ngăn; mảng chứa các món ở ngăn đó.
2. Tính hàm băm ra ngay ngăn cần mở, `O(1)` trung bình, không phụ thuộc số món.
   Danh sách xếp vần vẫn phải chia đôi nhiều lần: `O(log n)`.
3. Nhất quán, rải đều, tính nhanh. Không nhất quán thì cùng một khóa lúc cất ra
   ngăn này, lúc tìm ra ngăn khác: không bao giờ tìm lại được.
4. Hai khóa khác nhau rơi vào cùng một ngăn. Số khóa có thể có là vô số, số ngăn
   có hạn, nên chắc chắn có khóa chung ngăn.
5. Nối chuỗi: nối món mới vào danh sách liên kết ở chính ngăn đó. Địa chỉ mở:
   dò sang ngăn kế tiếp tới khi gặp ngăn trống, cất ở đó.
6. `mai` = 13 + 1 + 9 = 23, ngăn 3, va chạm với `binh`. `khoa` = 11 + 8 + 15 +
   1 = 35, ngăn 5. Ngăn 5 đang trống, nên `khoa` không va chạm với tên nào.
7. ngăn 0: `chi`; ngăn 1: `tu`; ngăn 3: `binh` → `mai`; ngăn 4: `hoa` → `huy`;
   ngăn 5: `khoa`; ngăn 7: `lan`; ngăn 8: `nam`. Ngăn 2, 6, 9 trống.
8. Số món ÷ số ngăn. 6 ÷ 8 = 0,75: vừa chạm ngưỡng; thêm một món nữa (7 ÷ 8 =
   0,875) chắc chắn phải nới.
9. Ngăn được tính bằng "chia cho số ngăn lấy dư". Số ngăn đổi thì kết quả đổi;
   giữ vị trí cũ thì lần tìm sau tính ra ngăn mới và không thấy món.
10. Trung bình `O(1)`, xấu nhất `O(n)`. Xấu nhất khi mọi khóa rơi vào cùng một
    ngăn (hàm băm tệ hoặc bảng quá đầy).
11. (a) Map từ → số đếm. (b) Set. (c) Map từ → nghĩa.
12. Món bị đẩy qua ngăn đó khi va chạm sẽ bị "đứt đường": lần tìm sau dừng ở
    ngăn trống và kết luận sai là không có. Phải đánh dấu "đã xóa".

</details>
