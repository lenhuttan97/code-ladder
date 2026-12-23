title: "GIL bên trong: một chìa khóa cho cả trình thông dịch"
+ https://docs.python.org/3/howto/free-threading-python.html
+ https://docs.python.org/3/library/sys.html#sys.setswitchinterval
+ https://peps.python.org/pep-0779/  # criteria for supported status

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích GIL bảo vệ cái gì và không bảo vệ cái gì.
2. Nêu hai lúc GIL được nhả.
3. Đọc số đo để biết một chương trình có bị GIL giới hạn không.
4. Trình bày bản free-threaded: được gì, trả giá gì, kiểm tra thế nào.

# Giải thích

Bài 060 nói mỗi đối tượng có một số đếm tham chiếu, và nó đổi liên tục. Hai thread cùng tăng một số đếm mà không phối hợp thì số đếm sai, và đối tượng bị hủy khi vẫn còn người dùng.

## Một khóa cho tất cả

CPython bản thường giải quyết bằng một khóa duy nhất, **GIL** (global interpreter lock). Thread phải giữ GIL mới được chạy bytecode. Vì vậy tại mỗi thời điểm chỉ một thread chạy mã Python, dù máy có 16 nhân.

## GIL được nhả khi nào?

1. **Khi chờ**: đọc mạng, đọc đĩa, `sleep`. Một số thư viện C cũng nhả khi tính toán lâu, như `hashlib`, `zlib`, NumPy.
2. **Khi thread khác xin**: sau 5 mili giây, thread đang chạy phải nhường ở một điểm an toàn.

## Bản free-threaded

Từ Python 3.13 có bản dựng không có GIL, và Python 3.14 chính thức hỗ trợ nó (PEP 779). Đó là một **bản cài riêng**, tên thường có chữ `t` ở cuối, ví dụ `python3.14t`. Bản mặc định vẫn có GIL. Bỏ GIL đòi hỏi cách đếm tham chiếu mới và khóa riêng trong từng list, dict.

# Ví dụ

## Ví dụ mẫu (I Do): cùng code, hai bản Python

`measure.py` cho 1 thread rồi 4 thread, mỗi thread làm trọn một phần việc:

@@code measure.py

Số đo trong container Docker trên một máy 16 nhân, 2026-12-22. Máy của bạn sẽ ra số khác:

```
Python 3.14.11, standard build, GIL enabled: True
counting (CPU): 1 thread 0.22 s, 4 threads 1.28 s for 4x the work
sleeping (waiting): 1 thread 0.50 s, 4 threads 0.50 s for 4x the work
Python 3.14.11, free-threaded build, GIL enabled: False
counting (CPU): 1 thread 0.36 s, 4 threads 0.54 s for 4x the work
sleeping (waiting): 1 thread 0.50 s, 4 threads 0.50 s for 4x the work
```

Đọc từng cặp:

1. **Đếm số, bản thường**: việc gấp 4 mà thời gian gấp gần 6. Các thread xếp hàng, cộng thêm phí tranh khóa.
2. **Đếm số, không GIL**: việc gấp 4 mà thời gian chỉ gấp 1,5. Bốn nhân cùng chạy.
3. **Một thread, không GIL**: chậm hơn (0,36 so với 0,22). Tài liệu Python 3.14 nói mức chậm một thread khoảng 5–10% trên bộ đo pyperformance. Vòng lặp nhỏ này bị nặng hơn, nên hãy đo chính chương trình của bạn.
4. **Chờ**: như nhau ở cả hai bản, vì chờ thì đã nhả GIL.

Chạy lại bằng `uv`:

```bash
uv run --no-project --python 3.14 python measure.py
uv run --no-project --python 3.14t python measure.py
```

## Thread không cần tự nguyện nhường

@@code switching.py

@@out switching.py

Thread `busy` lặp vô tận mà không nhả gì, nhưng thread chính vẫn chạy đủ 20 lần, nhờ cơ chế xin nhường sau mỗi 5 ms.

## Cùng làm (We Do): GIL có bảo vệ kho hàng không?

Còn một món hàng, hai người mua. `misconception_counter.py`:

@@code misconception_counter.py

`Barrier` buộc cả hai thread dừng giữa lúc kiểm tra và lúc trừ, để lỗi hiếm gặp xảy ra mọi lần. Điền dự đoán:

```
Không khóa: bán ____ món, còn ____
Có khóa:    bán ____ món, còn ____
Bản có GIL vẫn sai vì: ____
```

@@out misconception_counter.py

Đáp án: GIL giữ cho **từng thao tác nội bộ** không hỏng. Chuỗi "kiểm tra rồi trừ" gồm nhiều lệnh, và GIL có thể đổi chủ ở giữa. Bảo vệ quy tắc nghiệp vụ là việc của `Lock` do bạn đặt.

## Tự làm (You Do)

1. Chạy `measure.py` trên máy bạn, thêm trường hợp 2 và 8 thread. Vẽ thời gian theo số thread.
2. Viết `Cache.get(key)` sao cho 20 thread cùng hỏi một khóa thì `load` chỉ chạy một lần.
3. Với một thư viện C bạn đang dùng, tìm xem nó đã hỗ trợ free-threaded chưa. Nếu chưa, điều gì xảy ra khi import?

Lời giải bài 2:

@@code you_do.py

@@out you_do.py

Khóa này còn thô: hai khóa khác nhau cũng phải chờ nhau trong lúc `load`. Chấp nhận được khi `load` nhanh. Bài 3: Python có thể **bật lại GIL** cho cả tiến trình và in cảnh báo. Kiểm tra bằng `sys._is_gil_enabled()`.

# Lỗi hay gặp

## 1. "Có GIL nên không cần Lock"

Ví dụ ở phần Cùng làm bác bỏ câu này. Code dựa vào may mắn của GIL sẽ lộ lỗi nhiều hơn khi chuyển sang bản free-threaded.

## 2. "GIL làm thread vô dụng"

Với việc chờ (mạng, đĩa, cơ sở dữ liệu), 4 thread nhanh gấp 4, như dòng `sleeping`. GIL chỉ chặn việc tính toán bằng mã Python thuần.

## 3. Cài bản free-threaded rồi chờ mọi thứ nhanh lên

Chương trình một thread sẽ chậm đi một chút và dùng nhiều bộ nhớ hơn. Chỉ có lợi khi bạn thật sự chia việc CPU ra nhiều thread, và các thư viện C bạn dùng đã hỗ trợ.

## 4. Dùng chung iterator giữa các thread

Tài liệu của bản free-threaded cảnh báo: nhiều thread cùng đọc một iterator có thể thấy phần tử lặp hoặc thiếu. Sửa: dùng `queue.Queue`, hoặc chia dữ liệu trước cho từng thread.

# Tóm tắt

- GIL bảo vệ phần bên trong của trình thông dịch, trước hết là số đếm tham chiếu.
- Nó được nhả khi chờ, và phải nhường sau khoảng 5 ms nếu có thread khác xin.
- Nhiều thread giúp việc chờ, không giúp việc tính bằng Python thuần trên bản thường.
- Bản free-threaded được hỗ trợ chính thức từ 3.14, là bản cài riêng, có giá cho code một thread.
- Quy tắc nghiệp vụ vẫn cần `Lock` ở mọi bản.

Bài tiếp theo: `062-gil-case-study`, chọn thread, process hay async cho ba bài toán.
=====QUIZ
# Quiz: GIL bên trong

Trả lời mà không mở lại bài.

1. GIL sinh ra để bảo vệ cái gì? Nêu một chuyện hỏng cụ thể nếu bỏ nó đi mà không thay bằng gì.
2. Kể hai lúc một thread nhả GIL.
3. Đoán kết quả: 4 thread, mỗi thread tính 1 giây bằng Python thuần, bản thường. Khoảng bao nhiêu giây? Còn nếu mỗi thread `sleep(1)`?
4. Đoạn `if stock.left > 0: stock.left -= 1` chạy trên hai thread, có GIL. An toàn không? Vì sao?
5. Bản free-threaded có phải là mặc định của Python 3.14 không? Dùng nó thế nào?
6. Nêu hai cái giá của bản free-threaded.
7. Bạn chạy `python3.14t` nhưng 4 thread vẫn không nhanh hơn. Kiểm tra điều gì đầu tiên?
8. Vì sao bốn thread gọi API nhanh gần gấp bốn dù có GIL?

<details><summary>Đáp án gợi ý</summary>

1. Trạng thái bên trong trình thông dịch, nhất là số đếm tham chiếu. Đếm sai thì đối tượng bị hủy khi vẫn đang được dùng.
2. Khi chờ I/O (hoặc trong thư viện C có nhả), và khi thread khác xin sau khoảng 5 ms.
3. Khoảng 4 giây hoặc hơn; khoảng 1 giây.
4. Không. Kiểm tra và trừ là nhiều lệnh, thread khác có thể chen giữa. Sai thường gặp: nghĩ GIL bảo vệ cả đoạn code.
5. Không. Là bản cài riêng, ví dụ `uv run --python 3.14t`.
6. Code một thread chậm hơn (tài liệu 3.14 nói khoảng 5–10%), tốn bộ nhớ hơn, thư viện C phải hỗ trợ.
7. `sys._is_gil_enabled()`: một thư viện C chưa hỗ trợ có thể đã bật lại GIL.
8. Trong lúc chờ mạng, thread nhả GIL nên các thread khác chạy tiếp.

</details>
