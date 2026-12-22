# Quiz: Thao tác bit nâng cao

Trả lời mà không mở lại bài.

1. Trong phép cộng nhị phân, `a ^ b` và `(a & b) << 1` là gì? Vì sao phải dịch trái?
2. Chạy tay `6 + 3` bằng hai phép đó, ghi từng vòng.
3. `-1` trông thế nào trong 8 bit? Còn `-2`?
4. Vì sao đoạn cộng bằng bit chạy mãi trong Python với `-1` và `1`, nhưng dừng trong Java?
5. Viết `-b` mà không dùng dấu trừ.
6. Trong Java, `Integer.MAX_VALUE + 1` cho gì? Có ngoại lệ không?
7. Vì sao so `result * 10 + digit > limit` là sai trong ngôn ngữ có số nguyên cố định? Viết lại cho đúng.
8. `-13 % 10` trong Python và trong Java ra bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. Tổng không nhớ và phần nhớ. Nhớ thuộc về cột kế bên trái.
2. `0110, 0011` thành `0101, 0100`; thành `0001, 1000`; thành `1001, 0000`: 9.
3. `11111111`; `11111110`.
4. Số âm trong Python như có vô hạn bit 1 bên trái nên phần nhớ không hết. `int` Java chỉ có 32 bit, bit nhớ rơi ra ngoài.
5. `~b + 1`.
6. `Integer.MIN_VALUE`, không có ngoại lệ.
7. Vế trái tràn trước khi so. `result > (limit - digit) / 10`.
8. 7 và -3.

</details>
