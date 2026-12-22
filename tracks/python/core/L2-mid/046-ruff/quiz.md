# Quiz: Ruff

Trả lời mà không mở lại bài.

1. Linter và formatter khác nhau thế nào? Cái nào có thể tìm ra bug?
2. Lệnh nào dùng trong CI để kiểm tra định dạng mà không sửa file?
3. `F401 [*]` ở cuối dòng báo lỗi có ý nghĩa gì?
4. Vì sao Ruff không tự sửa `except:` trống?
5. `def add(item, items=[])` bị báo `B006`. Bug là gì? Viết lại.
6. Đồng nghiệp viết `# noqa` ở 30 dòng. Nêu vấn đề và cách viết đúng.
7. Viết cấu hình bật nhóm `F`, `I`, `B` và dòng dài tối đa 100.
8. Vì sao nên để việc định dạng cả dự án trong một commit riêng?

<details><summary>Đáp án gợi ý</summary>

1. Formatter chỉ đổi hình thức; linter tìm chỗ đáng ngờ và có thể tìm ra bug.
2. `ruff format --check`.
3. Import không dùng; Ruff tự sửa được bằng `--fix`.
4. Nó không biết bạn định bắt loại lỗi nào.
5. Danh sách mặc định được dùng chung cho mọi lần gọi. `items=None`, rồi tạo mới bên trong.
6. Mọi lỗi trên các dòng đó đều bị che. `# noqa: <mã>` kèm lý do.
7. `[tool.ruff]` `line-length = 100`; `[tool.ruff.lint]` `select = ["F", "I", "B"]`.
8. Người review không phải tìm thay đổi thật giữa hàng nghìn dòng định dạng.

</details>
