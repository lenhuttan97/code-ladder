# Quiz: Biểu thức chính quy

Trả lời mà không mở lại bài.

1. Viết mẫu cho biển số dạng `51F-123.45`: hai chữ số, một chữ hoa, gạch ngang, ba chữ số, dấu chấm, hai chữ số.
2. Khác nhau giữa `re.search` và `re.fullmatch`? Dùng cái nào để kiểm tra ô nhập liệu?
3. Đoán kết quả: `re.findall(r"\d+", "a1b22c333")`.
4. Đoán kết quả: `re.findall(r"(\w)\d", "a1 b2")`. Vì sao không có chữ số?
5. Với `'"một" và "hai"'`, mẫu `r'"(.*)"'` cho gì? Sửa để lấy riêng từng từ.
6. Vì sao nên viết `r"\bcat\b"` với tiền tố `r`? Không có thì `\b` thành gì?
7. Tìm lỗi: `name = re.search(r"name=(\w+)", line).group(1)`.
8. Với mỗi việc, chọn regex hay cách khác: (a) kiểm tra file có đuôi `.csv`; (b) lấy mọi số tiền trong một email; (c) đọc một file JSON.

<details><summary>Đáp án gợi ý</summary>

1. `r"\d{2}[A-Z]-\d{3}\.\d{2}"`. Hay quên thoát dấu chấm.
2. `search` tìm ở bất kỳ đâu; `fullmatch` đòi cả chuỗi khớp. Kiểm tra ô nhập dùng `fullmatch`.
3. `['1', '22', '333']`.
4. `['a', 'b']`: có nhóm thì `findall` chỉ trả về nhóm.
5. `['một" và "hai']`. Dùng `r'"(.*?)"'` hoặc `r'"([^"]*)"'`.
6. Trong chuỗi thường, `\b` là ký tự backspace, không phải ranh giới từ.
7. Không khớp thì `search` trả về `None` và `.group` báo `AttributeError`.
8. (a) `endswith(".csv")`; (b) regex; (c) module `json`.

</details>
