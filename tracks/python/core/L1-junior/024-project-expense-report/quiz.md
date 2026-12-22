# Quiz: Mini-project báo cáo chi tiêu

1. Kể bốn bước xử lý dữ liệu. Bước nào trong dự án đọc `expenses.csv`, bước nào
   không cần biết tới file?
2. Vì sao `load_expenses` trả về cả `problems` thay vì tự `print`?
3. `reader.line_num` giúp gì cho người dùng?
4. Vì sao tháng viết dạng `2026-01` chứ không phải `1/2026`?
5. **Đoán output.**
   ```python
   totals = {}
   for month, amount in [("01", 5), ("02", 7), ("01", 3)]:
       totals[month] = totals.get(month, 0) + amount
   print(totals)
   ```
6. **Đoán output.**
   ```python
   print(sorted(["2026-10", "2026-2", "2026-01"]))
   ```
7. Chạy `python3 report.py a.csv`, `sys.argv` có mấy phần tử? Chương trình làm
   gì?
8. **Tìm lỗi.** Đoạn dưới báo gì? Sửa thế nào?
   ```python
   report = {}
   report["2026-01"]["đi lại"] = 30000
   ```
9. **Tìm lỗi.** Tổng tiền thấp hơn sổ tay của bạn, không có lỗi nào hiện ra. Bạn
   nghi chỗ nào trong code trước tiên?
10. Ngày `2026-02-29` trong CSV có được nhận không? Vì sao?

<details>
<summary>Đáp án gợi ý</summary>

1. Đọc, làm sạch, tính, ghi. `load_expenses` lo đọc và làm sạch;
   `total_by_month` chỉ nhận list nên không cần biết file.
2. Chỗ gọi quyết định in, ghi vào báo cáo hay dừng; hàm dễ kiểm tra hơn.
3. Biết đúng dòng cần mở ra sửa.
4. Sắp theo chữ trùng với thứ tự thời gian.
5. `{'01': 8, '02': 7}`.
6. `['2026-01', '2026-10', '2026-2']`. Thiếu số 0 ở tháng 2 nên sai thứ tự; phải
   ghi `2026-02`.
7. Hai: `report.py` và `a.csv`. Chương trình in cách dùng rồi thoát với mã 1.
8. `KeyError: '2026-01'`. Tạo `report["2026-01"] = {}` trước, hoặc gán
   `report["2026-01"] = {"đi lại": 30000}`.
9. Chỗ `except` bỏ qua dòng hỏng mà không báo.
10. Không. Năm 2026 không nhuận nên `date.fromisoformat` báo `ValueError`, dòng
    đó vào `problems`.

</details>
