title: "Capstone: dạy lại một chủ đề Python"
+ https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects

# Mục tiêu

Sau bài này, người học làm được:

1. Biến một điều gây ngạc nhiên trong Python thành bài giảng ngắn.
2. Chọn đúng một hiểu lầm để sửa, và dựng ví dụ làm nó lộ ra.
3. Giải thích cơ chế ở mức người mới hiểu mà không nói sai.
4. Kiểm tra độ dài và số thuật ngữ của lời giảng trước khi quay video.

# Giải thích

Phần L4 đi qua bytecode, bộ nhớ, GIL, profile, kiểu và đóng gói. Bạn không cần dạy hết. Một bài giảng tốt chỉ sửa **một** hình dung sai trong đầu người nghe.

## Bắt đầu từ điều người ta tưởng

Với mỗi chủ đề, hỏi: người mới đang nghĩ gì, và khi nào suy nghĩ đó làm họ viết code hỏng?

| Chủ đề | Người mới tưởng | Sự thật |
|---|---|---|
| Giá trị mặc định (060) | tạo mới mỗi lần gọi | tạo một lần khi định nghĩa hàm |
| `+=` (059) | một thao tác | đọc, cộng, ghi |
| Thread (061) | bốn thread nhanh gấp bốn | chỉ khi đang chờ, hoặc không có GIL |
| Tối ưu (064) | sửa chỗ trông xấu | sửa chỗ profile chỉ ra |

Cột giữa là tình huống mở bài. Cột phải là điều họ phải tự rút ra sau ví dụ.

## Khung sáu bước

Đoán → chạy → ngạc nhiên → giải thích → sửa → tình huống mới. Bước cuối quan trọng nhất: hiểu là áp dụng được cho code chưa từng thấy.

# Ví dụ

## Ví dụ mẫu (I Do): giỏ hàng dùng chung

**Câu hỏi**: vì sao giỏ hàng của Minh có trà của Lan?

@@code teaching_demo.py

Lời giảng:

> "Hàm này thêm món vào giỏ. Không đưa giỏ thì nó dùng giỏ rỗng. Lan thêm trà, Minh thêm sữa. In giỏ của Lan ra được gì?"

*Dừng ở đây. Người nghe nói `['tea']`.*

@@out teaching_demo.py

> "Cả hai có cùng một giỏ. Dòng thứ ba xác nhận: đó là cùng một list."

*Con số trước, cơ chế sau. `is` đã học, nên dùng được.*

> "Khi nào Python tạo list rỗng kia? Không phải lúc gọi hàm. Nó tạo một lần, lúc đọc dòng `def`, rồi cất luôn trong hàm. Dòng cuối cho xem chỗ cất."

*Một cơ chế duy nhất. Không nhắc bytecode hay frame, dù bạn biết.*

> "Cách sửa: mặc định là `None`, tạo list bên trong hàm. Phần thân chạy lại mỗi lần gọi."

@@code teaching_fix.py

@@out teaching_fix.py

> "Câu cuối: `def log(message, at=datetime.now())`. Gọi hàm lúc 9 giờ và lúc 10 giờ thì `at` là gì?"

*Không có list nào ở đây. Người trả lời "cùng một giờ, lúc chương trình khởi động" đã hiểu cơ chế, không chỉ thuộc quy tắc "đừng dùng list làm mặc định".*

## Cùng làm (We Do): các hàm nhớ số

Ví dụ thứ hai có cùng họ với hiểu lầm trên:

@@code transfer_demo.py

@@out transfer_demo.py

Hoàn thành khung cho dòng đầu:

```
Người mới tưởng:  mỗi lambda nhớ ____
Dự đoán:          ____
Kết quả:          [2, 2, 2]
Cơ chế:           lambda nhớ ____, và đọc giá trị lúc ____
Cách sửa:         ____
Tình huống mới:   ____
```

Đáp án tham khảo: giá trị `number` lúc nó được tạo; `[0, 1, 2]`; tên biến `number`, lúc được gọi, khi vòng lặp đã xong; dùng giá trị mặc định `number=number` để chốt ngay; "tạo ba nút bấm trong vòng lặp, bấm nút đầu thì in ra số mấy?".

Điều thú vị là cách sửa dùng đúng cơ chế đã gây lỗi ở ví dụ trước: giá trị mặc định được tính một lần.

## Tự làm (You Do): bài giảng của bạn

1. Chọn một dòng trong bảng ở phần Giải thích, hoặc tự thêm một dòng.
2. Viết ví dụ dưới 15 dòng khiến hiểu lầm lộ ra. Chạy trên Python bạn sẽ quay.
3. Viết lời giảng theo sáu bước. Kiểm tra độ dài và thuật ngữ bằng `reading_time.py`:

@@code reading_time.py

@@out reading_time.py

4. Giảng cho một người. Ghi lại dự đoán của họ **trước** khi chạy. Nếu họ đoán đúng ngay, bạn đã chọn hiểu lầm không ai mắc; đổi chủ đề hoặc đổi người nghe.
5. Một tuần sau, hỏi lại họ câu cuối. Câu trả lời đó mới là điểm của bài giảng.

# Lỗi hay gặp

## 1. Dạy quy tắc thay cho cơ chế

"Đừng bao giờ dùng list làm giá trị mặc định." Đúng, và người nghe vẫn viết `at=datetime.now()`. Sửa: dạy "mặc định được tạo một lần"; quy tắc tự rút ra.

## 2. Ví dụ không có người thật

`def f(x=[])` với `a`, `b`, `foo` không gợi ra vì sao kết quả là xấu. Sửa: giỏ hàng của Lan lẫn đồ của Minh thì ai cũng thấy là hỏng.

## 3. Đưa nội dung L4 vào bài cho người mới

Kể thêm rằng list nằm trong `__defaults__`, hàm là đối tượng, bytecode `MAKE_FUNCTION`... Sửa: mỗi bài nhiều nhất ba thuật ngữ mới. In ra `__defaults__` để làm bằng chứng thì được, giảng về nó thì thôi.

## 4. Nói "Python bị lỗi thiết kế"

Người nghe nhớ câu chê và quên cơ chế. Sửa: chỉ ra chỗ cơ chế này có ích, như cách chốt giá trị trong vòng lặp ở phần Cùng làm.

# Tóm tắt

- Mỗi bài giảng sửa một hiểu lầm.
- Đoán, chạy, ngạc nhiên, giải thích, sửa, tình huống mới.
- Dạy cơ chế; quy tắc là hệ quả.
- Nhiều nhất ba thuật ngữ mới, ví dụ có người và có hậu quả.
- Điểm số là câu trả lời của người nghe sau một tuần.

Đây là bài cuối của `python/core`. Đi tiếp với `python/fastapi`, `python/django`, hoặc `llm/core`.
=====QUIZ
# Quiz: Dạy lại một chủ đề Python

Trả lời mà không mở lại bài.

1. Kể sáu bước của khung bài giảng.
2. `def add(item, cart=[])`: list rỗng được tạo lúc nào? Được cất ở đâu?
3. Sửa hàm ở câu 2 và giải thích vì sao cách sửa có tác dụng.
4. `def log(message, at=datetime.now())` sai ở đâu? Lỗi này giống câu 2 ở điểm nào?
5. Dự đoán: `fs = [lambda: n for n in range(3)]; print(fs[0]())`. Giải thích cho người mới bằng một câu.
6. Vì sao dạy "đừng dùng list làm mặc định" là chưa đủ?
7. Người nghe đoán đúng kết quả ngay từ đầu. Điều đó nói gì về bài giảng?
8. Chọn một hiểu lầm về thread và viết câu hỏi "tình huống mới" cho nó.

<details><summary>Đáp án gợi ý</summary>

1. Đoán, chạy, ngạc nhiên, giải thích, sửa, tình huống mới.
2. Một lần, khi câu lệnh `def` chạy. Cất trong đối tượng hàm (`__defaults__`).
3. Mặc định `None`, tạo list trong thân hàm. Thân hàm chạy lại mỗi lần gọi nên mỗi lần có list mới.
4. Thời gian được tính một lần lúc định nghĩa, nên mọi dòng log có cùng giờ. Cùng cơ chế: mặc định chỉ được tính một lần.
5. In ra 2. Lambda nhớ tên `n`, và chỉ đọc giá trị khi được gọi, lúc vòng lặp đã xong.
6. Người nghe không nhận ra cùng cơ chế ở dạng khác, như `datetime.now()`.
7. Hiểu lầm đó không có ở người này; bài giảng chưa sửa được gì. Chọn chủ đề hoặc người nghe khác.
8. Ví dụ: "Bốn thread, mỗi thread chờ máy chủ 1 giây. Tổng cộng bao lâu? Còn nếu mỗi thread tính toán 1 giây thì sao?"

</details>
