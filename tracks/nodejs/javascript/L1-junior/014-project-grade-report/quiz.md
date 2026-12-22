# Quiz: Mini-project bảng điểm

1. Vì sao `console.log` không nằm trong `average` hay `rank`?
2. Lưu học sinh dạng `["Lan", [9, 8]]` có nhược điểm gì?
3. Vì sao không làm tròn điểm trước khi xếp hạng?
4. `average([])` nếu không kiểm tra sẽ cho gì? Hậu quả với `filter((s) => s < 5)`?
5. **Đoán output.** `console.log((7).toFixed(2), typeof (7).toFixed(2));`
6. **Đoán output.** `console.log("ab".padEnd(4) + "|");`
7. `rank` dùng `sort` (sửa tại chỗ) mà danh sách gốc không đổi. Vì sao?
8. **Tìm lỗi.** Thứ hạng bị sai khi có người điểm `NaN`. Bạn tìm nguyên nhân ở hàm nào?
9. Cần thêm "điểm cao nhất lớp mỗi môn". Dùng lại phần nào của `subjectAverages`?
10. Viết dữ liệu kiểm tra nhỏ nhất cho `needHelp` gồm một người đúng 5 điểm. Kết quả phải là gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Hàm trả về giá trị thì dùng tiếp và kiểm tra được; in là việc của chương trình chính.
2. `student[1]` không cho biết nghĩa; đổi thứ tự là hỏng mọi nơi.
3. Hai điểm gần nhau thành bằng nhau, thứ hạng sai.
4. `NaN`; so với 5 luôn sai nên người đó biến mất khỏi danh sách cần giúp.
5. `7.00 string`.
6. `ab  |`.
7. `map` tạo mảng mới, `sort` chỉ sắp mảng đó.
8. `average`, trường hợp mảng rỗng, hoặc điểm là chuỗi/`undefined`.
9. Phần gom `column`; thay tổng bằng `Math.max(...column)`.
10. `[["A", 5]]` cho `[]`, vì điều kiện là nhỏ hơn 5.

</details>
