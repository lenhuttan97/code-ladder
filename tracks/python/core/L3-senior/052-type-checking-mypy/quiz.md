# Quiz: mypy trên cả project

Trả lời mà không mở lại bài.

1. mypy in `Success` trên một file toàn hàm không chú thích. Kết luận được gì?
2. `Any` là gì, và vì sao nó làm lỗi lọt qua?
3. Hàm trả `int | None`. Viết hai dòng để mypy chấp nhận `price * 2` sau đó.
4. Project cũ có 800 lỗi khi bật `--strict`. Kế hoạch ba bước của bạn?
5. Điền chỗ trống để hàm giữ kiểu phần tử: `def last[____](items: list[____]) -> ____:`
6. `Protocol` khác lớp cha trừu tượng (ABC) ở điểm nào khi dùng?
7. Vì sao không được truyền `list[int]` vào tham số `list[float]`? Sửa chữ ký hàm thế nào nếu hàm chỉ đọc?
8. API trả về JSON có `"age": "12"`, hàm khai `-> int`, mypy báo `Success`. Vì sao vẫn hỏng khi chạy?
9. Khi nào chấp nhận `# type: ignore`, và nên viết thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Gần như không: mypy bỏ qua thân các hàm đó.
2. Kiểu "gì cũng được"; mọi phép toán với nó đều được cho qua.
3. `if price is None:` rồi `raise` hoặc `return`.
4. Sửa lỗi ở mức mặc định; bật chặt cho module mới hoặc quan trọng; mở rộng dần.
5. `T`, `T`, `T`.
6. Lớp dùng được chỉ cần có đúng phương thức, không phải kế thừa hay sửa lớp đó.
7. Hàm có thể thêm số thực vào danh sách. Dùng `Sequence[float]` hoặc `Iterable[float]`.
8. `json.loads` trả `Any`; chú thích không kiểm tra giá trị lúc chạy.
9. Khi thư viện khai báo sai và không sửa được. Ghi mã lỗi cụ thể kèm lý do.

</details>
