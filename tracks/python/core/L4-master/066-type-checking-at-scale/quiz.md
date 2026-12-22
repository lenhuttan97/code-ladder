# Quiz: Type checking quy mô lớn

Trả lời mà không mở lại bài.

1. Mypy báo "no issues found" trên codebase 50 000 dòng chưa có type hint. Kết luận được gì?
2. `check_untyped_defs` khác `disallow_untyped_defs` thế nào?
3. Mô tả ba nhóm module và chiều thay đổi của mỗi nhóm.
4. Vì sao module nền ít phụ thuộc nên được siết trước?
5. "Bánh cóc" giải quyết vấn đề gì so với việc bắt sửa hết 3000 lỗi trước khi bật CI?
6. Đồng nghiệp đưa số lỗi về 0 bằng cách đổi mọi kiểu thành `Any`. Điều gì đã mất?
7. CI đỏ sáng nay dù không ai đổi code. Nêu một nguyên nhân liên quan tới mypy.
8. Trong lúc thêm kiểu, bạn phát hiện một hàm có thể nhận `None` và sẽ hỏng. Làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Gần như không gì cả: thân hàm chưa có kiểu bị bỏ qua. Sai thường gặp: coi đó là bằng chứng code đúng.
2. Cái đầu kiểm tra thân của hàm chưa có kiểu. Cái sau báo lỗi vì hàm chưa có kiểu.
3. Đã siết: chỉ thêm. Bình thường: luật mặc định. Đang nợ: bỏ qua lỗi, chỉ bớt.
4. Kiểu của nó lan tới mọi nơi gọi, và nó không phải chờ kiểu của module khác.
5. Bật được ngay hôm nay, chặn lỗi mới, trả nợ cũ dần mà không chặn việc của ai.
6. Mọi kiểm tra ở nơi dùng các giá trị đó. `Any` khớp với mọi thứ.
7. Phiên bản mypy không ghim, bản mới phát hiện thêm lỗi.
8. Tách commit: thêm kiểu trước (kể cả `| None`), rồi sửa lỗi ở commit khác, có test cho trường hợp `None`.

</details>
