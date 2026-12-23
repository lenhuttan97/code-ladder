title: "Bytecode: Python thật sự chạy cái gì"
+ https://docs.python.org/3/whatsnew/3.14.html
+ https://docs.python.org/3/reference/executionmodel.html  # names and scopes
+ https://peps.python.org/pep-0659/  # specializing adaptive interpreter

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc bytecode của một hàm ngắn bằng `dis` và theo dõi stack.
2. Giải thích frame và vòng lặp đánh giá.
3. Dùng bytecode để lý giải hai chuyện khó hiểu: `UnboundLocalError` và việc `+=` không nguyên khối.
4. Biết điều gì trong bytecode không được dựa vào.

# Giải thích

Bài 034 cho thấy `a + b` gọi `__add__`. Ai gọi? Ở giữa mã nguồn và kết quả còn một tầng nữa mà bài này mở ra.

## Biên dịch rồi mới chạy

CPython dịch mã nguồn thành **bytecode**: dãy lệnh nhỏ cho một máy ảo. Bước này xảy ra khi nạp file, kết quả của module được cất trong `__pycache__`. Mỗi hàm mang bytecode của mình trong đối tượng `__code__`.

## Máy ảo dùng stack

Lệnh không nhận tham số bằng tên. Nó lấy giá trị ở đỉnh **stack** và đặt kết quả trở lại. Tính `price * count + 5`: đẩy hai số, nhân (lấy hai, trả một), đẩy 5, cộng.

## Frame là một lần gọi hàm

Mỗi lần gọi hàm có một **frame**: biến cục bộ, stack riêng, và vị trí lệnh đang chạy. Traceback chính là dãy frame in ra. **Vòng lặp đánh giá** lấy lệnh kế tiếp của frame hiện tại, thực hiện, rồi lặp lại.

# Ví dụ

Tên lệnh thay đổi theo từng phiên bản Python. Kết quả ở đây chạy trên Python 3.14; ở bản khác, `run.sh` có thể báo khác output.

## Ví dụ mẫu (I Do): đọc một hàm

@@code read_bytecode.py

@@out read_bytecode.py

Cột trái là số dòng trong file. Theo dõi stack với `price = 10`, `count = 3`:

| Lệnh | Stack sau lệnh |
|---|---|
| `LOAD_FAST_BORROW_LOAD_FAST_BORROW` | 10, 3 |
| `BINARY_OP (*)` | 30 |
| `LOAD_SMALL_INT 5` | 30, 5 |
| `BINARY_OP (+)` | 35 |
| `RETURN_VALUE` | trả 35 |

- `FAST` nghĩa là biến cục bộ, đọc theo số thứ tự, không phải tra tên trong `dict`.
- Tên dài là hai lệnh hay đi liền nhau được gộp làm một.
- `BORROW` là một tối ưu: đọc biến mà không tăng số đếm tham chiếu. Bài 060 giải thích số đếm này.

## Tự chạy bytecode

Cách chắc nhất để hiểu vòng lặp đánh giá là viết một cái. `tiny_vm.py` chạy được các hàm đơn giản:

@@code tiny_vm.py

@@code run_vm.py

@@out run_vm.py

`while` trong mã nguồn biến thành `POP_JUMP_IF_FALSE` và `JUMP_BACKWARD`: chỉ là đổi giá trị của `index`. Vòng lặp thật của CPython viết bằng C, có hàng trăm lệnh, nhưng cùng một khung.

## Nhìn thấy frame

@@code frames.py

@@out frames.py

Mỗi frame nhớ dòng đang chạy và biến cục bộ của riêng nó. Debugger và traceback đọc đúng những thứ này.

## Lệnh tự thay đổi khi chạy nhiều

@@code specialize.py

@@out specialize.py

Từ Python 3.11, một lệnh chạy đủ nhiều với cùng kiểu dữ liệu sẽ được thay bằng bản chuyên dụng (`BINARY_OP_ADD_INT`). Gặp kiểu khác thì nó quay về bản chung rồi chuyên hóa lại. Vì vậy hàm luôn nhận cùng một kiểu dữ liệu chạy nhanh hơn chút ít.

## Cùng làm (We Do): vì sao hàm này lỗi?

`broken_unbound.py`:

@@code broken_unbound.py

@@out broken_unbound.py

Dòng lỗi là `print`, dòng **trước** phép gán. Hoàn thành lời giải thích:

```
Trình biên dịch thấy phép gán `stock = ...` ở đâu đó trong hàm,
nên coi stock là biến ____ trong ____ hàm.
Lệnh đọc nó là LOAD_FAST..., không phải ____.
Lúc print chạy, ô của stock ____.
```

Đáp án: cục bộ; toàn bộ; `LOAD_GLOBAL`; chưa có giá trị. Phạm vi của tên được quyết định lúc biên dịch, cho cả hàm. Cách sửa tốt nhất là nhận `stock` làm tham số và trả về giá trị mới.

## Tự làm (You Do)

1. `60 * 60 * 24` trong hàm: phép nhân chạy mỗi lần gọi hay chỉ một lần?
2. List comprehension có tạo hàm con không? Tìm `MAKE_FUNCTION` trong bytecode.
3. Thêm lệnh `LOAD_GLOBAL` vào `tiny_vm.py` để hàm đọc được hằng số của module.

Lời giải bài 1 và 2:

@@code you_do.py

@@out you_do.py

Bài 1: trình biên dịch tính sẵn 86400. Cứ viết `60 * 60 * 24` cho dễ đọc. Bài 2: từ Python 3.12, comprehension được viết thẳng vào hàm, không còn hàm con.

# Lỗi hay gặp

## 1. "`counter += 1` là một thao tác"

`misconception_atomic.py`:

@@out misconception_atomic.py

Vì sao: bốn lệnh gồm đọc, đẩy số 1, cộng, ghi. Thread khác có thể chen vào giữa đọc và ghi. Sửa: dùng `threading.Lock` (bài 054). Bài 061 quay lại chuyện này.

## 2. Tối ưu bằng cách đếm lệnh bytecode

Ít lệnh hơn không có nghĩa là nhanh hơn: một lệnh `CALL` có thể chạy cả giây. Sửa: đo bằng `timeit` (bài 063). Dùng `dis` để hiểu, không dùng để so tốc độ.

## 3. Viết chương trình phụ thuộc vào tên lệnh

Tài liệu của `dis` nói bytecode là chi tiết cài đặt của CPython, có thể đổi giữa các phiên bản. `tiny_vm.py` cũng sẽ hỏng khi Python thêm lệnh mới; nó chỉ để học.

## 4. "Python là ngôn ngữ thông dịch nên không có bước biên dịch"

Có bước biên dịch, nên lỗi cú pháp ở dòng cuối làm cả file không chạy dòng nào. Nhưng nó không kiểm tra kiểu hay tên biến toàn cục, nên những lỗi đó chờ tới lúc chạy mới lộ.

# Tóm tắt

- Mã nguồn được dịch thành bytecode, lưu trong `__code__`.
- Máy ảo lấy và đặt giá trị trên stack của frame.
- Phạm vi của tên được quyết định lúc biên dịch, cho cả hàm.
- `+=` là nhiều lệnh, nên không an toàn giữa các thread.
- Bytecode là chi tiết của phiên bản: đọc để hiểu, đừng phụ thuộc.

Bài tiếp theo: `060-object-model-and-gc`, các giá trị trên stack sống bao lâu và ai dọn chúng.
=====QUIZ
# Quiz: Bytecode và trình thông dịch

Trả lời mà không mở lại bài.

1. Từ file `.py` tới lúc chạy có những bước nào?
2. Viết trạng thái stack sau từng lệnh khi tính `a - b * 2` với `a = 9`, `b = 4`.
3. Một frame giữ những gì? Traceback liên quan thế nào tới frame?
4. Hàm có `print(x)` ở dòng 1 và `x = 1` ở dòng 2, module có `x = 5`. Kết quả là gì và vì sao?
5. Vì sao đọc biến cục bộ nhanh hơn đọc biến toàn cục?
6. `counter += 1` gồm những việc gì ở mức bytecode? Hậu quả khi có hai thread?
7. Có nên thay `24 * 3600` bằng `86400` để chạy nhanh hơn không?
8. Đồng nghiệp muốn dùng số lệnh bytecode để chọn cách viết nhanh hơn. Bạn góp ý gì?

<details><summary>Đáp án gợi ý</summary>

1. Phân tích cú pháp, biên dịch thành bytecode (module có thể lấy từ `__pycache__`), rồi vòng lặp đánh giá chạy từng lệnh.
2. `9`; `9, 4`; `9, 4, 2`; `9, 8`; `1`.
3. Biến cục bộ, stack, vị trí lệnh, tham chiếu tới frame gọi nó. Traceback là chuỗi các frame lúc có lỗi.
4. `UnboundLocalError`. Có phép gán trong hàm nên `x` là biến cục bộ của cả hàm. Sai thường gặp: nghĩ dòng 1 in ra 5.
5. Biến cục bộ đọc theo số thứ tự trong frame; biến toàn cục phải tra theo tên.
6. Đọc, cộng, ghi. Hai thread có thể cùng đọc một giá trị cũ, làm mất một lần tăng.
7. Không. Trình biên dịch đã tính sẵn; giữ cách viết dễ đọc.
8. Mỗi lệnh có chi phí rất khác nhau. Hãy đo bằng `timeit` trên dữ liệu thật.

</details>
