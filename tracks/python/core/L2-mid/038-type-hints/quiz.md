# Quiz: Type hint

Trả lời mà không mở lại bài.

1. Python làm gì khi bạn gọi `double("ha")` với `def double(n: int) -> int`? Ai phát hiện lỗi này?
2. Viết chữ ký cho hàm nhận danh sách tên và trả về `dict` từ tên sang độ dài.
3. Hàm tìm người dùng, có thể không thấy. Kiểu trả về là gì? Người gọi phải làm gì trước khi dùng?
4. mypy báo `Item "None" of "str | None" has no attribute "upper"`. Nghĩa là gì, sửa thế nào?
5. Vì sao tham số nên là `Iterable[int]` thay vì `list[int]` khi hàm chỉ lặp?
6. `Protocol` khác kế thừa ở điểm nào?
7. `items = []` rồi `items.append(1)`. Vì sao `--strict` có thể đòi ghi kiểu?
8. Đồng nghiệp thêm `# type: ignore` vào 40 dòng cho CI xanh. Vấn đề là gì?

<details><summary>Đáp án gợi ý</summary>

1. Chạy bình thường, trả về `"haha"`. mypy hoặc trình soạn thảo phát hiện.
2. `def lengths(names: Iterable[str]) -> dict[str, int]`.
3. `User | None`. Kiểm tra `is None`.
4. Giá trị có thể là `None`. Thêm nhánh xử lý `None` trước khi gọi.
5. Người gọi truyền được tuple, set, generator; và hàm hứa không sửa danh sách.
6. Chỉ cần có đúng phương thức, không phải khai báo quan hệ với lớp nào.
7. Từ danh sách rỗng không biết kiểu phần tử. `items: list[int] = []`.
8. Lỗi thật vẫn còn, và lỗi mới trên các dòng đó cũng bị che.

</details>
