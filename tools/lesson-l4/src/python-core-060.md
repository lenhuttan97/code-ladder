title: "Object model và bộ nhớ: khi nào một đối tượng chết"
+ https://docs.python.org/3/reference/datamodel.html  # objects, __del__, __slots__
+ https://docs.python.org/3/library/weakref.html
+ https://docs.python.org/3/library/tracemalloc.html

# Mục tiêu

Sau bài này, người học làm được:

1. Vẽ tên và đối tượng, phân biệt `del` tên với việc đối tượng bị hủy.
2. Giải thích đếm tham chiếu và vì sao cần thêm bộ dọn vòng.
3. Tìm nguyên nhân bộ nhớ tăng mãi trong một chương trình Python.
4. Dùng `weakref` khi muốn trỏ tới mà không giữ sống.

# Giải thích

Ở bài 059, lệnh `LOAD_FAST_BORROW` đọc biến mà "không tăng số đếm tham chiếu". Bài này nói về số đếm đó.

## Biến là nhãn, đối tượng là vật

Mọi giá trị trong Python là một đối tượng có danh tính, kiểu và nội dung. Tên biến chỉ là nhãn dán lên đối tượng. Gán `b = a` dán thêm một nhãn, không chép gì. Phần tử của list, khóa của dict cũng là các nhãn kiểu này; gọi chung là **tham chiếu**.

## Đếm tham chiếu

CPython ghi trong mỗi đối tượng số tham chiếu đang trỏ tới nó. Số này về 0 là đối tượng bị hủy ngay lập tức. Vì thế file mở trong hàm thường đóng khi hàm kết thúc. Dù vậy, đó là hành vi của CPython, không phải cam kết của ngôn ngữ.

## Vòng tham chiếu

`left.other = right` và `right.other = left`: xóa hai tên đi, mỗi bên vẫn còn một tham chiếu từ bên kia. Số đếm không bao giờ về 0. **Bộ dọn vòng** (module `gc`) thỉnh thoảng đi tìm các nhóm chỉ trỏ lẫn nhau và dọn chúng.

# Ví dụ

## Ví dụ mẫu (I Do): đối tượng chết lúc nào?

@@code lifetime.py

@@out lifetime.py

1. `del first` gỡ một nhãn. Đối tượng A vẫn sống vì `second` còn trỏ tới. `del` không hủy đối tượng.
2. Gỡ nhãn cuối cùng thì A chết ngay, trước khi dòng kế tiếp chạy.
3. B và C không còn tên nào, nhưng vẫn giữ nhau. Chúng chỉ chết khi `gc.collect()` chạy.

Ví dụ tắt `gc` tự động để thấy rõ thời điểm. Trong chương trình thật, đừng tắt nó và cũng hiếm khi cần gọi bằng tay.

## Nhìn số đếm

@@code names.py

@@out names.py

Script in **chênh lệch**, vì bản thân số tuyệt đối gồm cả tham chiếu tạm của lần gọi hàm. List chứa cùng đối tượng hai lần thì cộng hai.

## Trỏ tới mà không giữ sống

@@code weak_cache.py

@@out weak_cache.py

Dict thường giữ ảnh sống mãi. `WeakValueDictionary` nhìn được ảnh chừng nào còn người khác dùng, rồi tự bỏ mục đó.

## Đối tượng tốn bao nhiêu?

@@code sizes.py

@@out sizes.py

`getsizeof` chỉ đo cái vỏ: list 1000 phần tử là 8056 byte cho các con trỏ, chưa kể 1000 số nguyên. `__slots__` bỏ `dict` của từng đối tượng, có ích khi bạn tạo hàng triệu đối tượng nhỏ. Đổi lại không gắn thêm thuộc tính mới được.

## Cùng làm (We Do): tìm chỗ rò rỉ

Một dịch vụ chạy vài ngày thì hết bộ nhớ. Đây là phần nghi ngờ (`misconception_leak.py`):

@@code misconception_leak.py

Trả lời trước khi xem kết quả:

```
Python có bộ dọn rác, vậy vì sao vẫn rò rỉ?        ____
Ai đang giữ các chuỗi?                             ____
Sửa một dòng để giới hạn:                          ____
```

@@out misconception_leak.py

Đáp án: bộ dọn chỉ dọn thứ **không ai giữ**; bảng nhớ của `@cache` giữ mọi kết quả từng tính; thay bằng `@lru_cache(maxsize=128)`. Hầu hết "rò rỉ" trong Python có dạng này: một dict, list hoặc cache ở mức module chỉ thêm mà không bớt.

## Tự làm (You Do)

1. Dự đoán: `a = []; a.append(a); del a`. Đếm tham chiếu có dọn được không?
2. Viết `Node` có `parent` và `children` sao cho bỏ gốc thì cả cây chết ngay, không cần `gc`.
3. Dùng `tracemalloc` so hai snapshot trong chương trình của bạn: dòng nào giữ thêm nhiều bộ nhớ nhất sau 1000 vòng lặp?

Lời giải bài 2:

@@code you_do.py

@@out you_do.py

Bài 1: không, list tự trỏ vào chính nó là vòng một phần tử; phải chờ `gc`.

# Lỗi hay gặp

## 1. So sánh giá trị bằng `is`

@@code misconception_is.py

@@out misconception_is.py

Vì sao: CPython tạo sẵn các số nguyên nhỏ (từ −5 tới 256) và dùng chung. `is` hỏi "có phải cùng một đối tượng", nên kết quả phụ thuộc chi tiết cài đặt. Sửa: dùng `==` cho giá trị. Chỉ dùng `is` cho `None` và những đối tượng duy nhất.

## 2. Dựa vào `__del__` để đóng tài nguyên

`__del__` có thể chạy rất muộn khi đối tượng nằm trong vòng, hoặc không chạy khi chương trình tắt. Sửa: dùng `with` (bài 033).

## 3. "`del x` giải phóng bộ nhớ của x"

`del` gỡ một nhãn. Còn nhãn khác thì đối tượng còn. Và khi đối tượng đã chết, bộ nhớ thường được Python giữ lại để dùng tiếp, nên con số của hệ điều hành có thể không giảm.

## 4. Giữ exception làm sống cả frame

Lưu `error` vào một list toàn cục thì traceback của nó giữ mọi frame, và mỗi frame giữ mọi biến cục bộ. Sửa: lưu chuỗi mô tả thay cho đối tượng lỗi.

# Tóm tắt

- Tên là nhãn; `del` gỡ nhãn.
- Số tham chiếu về 0 thì đối tượng chết ngay trong CPython.
- Vòng tham chiếu cần bộ dọn vòng.
- Rò rỉ trong Python thường là một cấu trúc sống lâu chỉ thêm mà không bớt.
- `weakref` trỏ tới mà không giữ sống.

Bài tiếp theo: `061-gil-internals`, ai bảo vệ các số đếm này khi có nhiều thread.
=====QUIZ
# Quiz: Object model và bộ nhớ

Trả lời mà không mở lại bài.

1. `b = a` với `a` là một list. Có bao nhiêu list? `b.append(1)` ảnh hưởng gì tới `a`?
2. Khi nào CPython hủy một đối tượng ngay lập tức?
3. Vì sao đếm tham chiếu không đủ? Vẽ một ví dụ nhỏ nhất.
4. Dịch vụ Python tăng bộ nhớ đều đặn dù có `gc`. Bạn tìm loại cấu trúc nào trước tiên?
5. `sys.getsizeof` của list 1 triệu chuỗi trả về khoảng 8 MB. Con số này thiếu gì?
6. `x is y` đúng với 256 và sai với 257. Kết luận gì về `is`?
7. Cần cache ảnh nhưng không muốn giữ ảnh không ai dùng. Dùng gì?
8. Vì sao không nên đóng file trong `__del__`?

<details><summary>Đáp án gợi ý</summary>

1. Một list, hai tên. `a` cũng thấy phần tử mới.
2. Khi số tham chiếu tới nó về 0.
3. Hai đối tượng trỏ lẫn nhau, hoặc một list chứa chính nó: không còn tên nào nhưng số đếm vẫn từ 1 trở lên.
4. Dict, list, cache ở mức module hoặc trong đối tượng sống lâu, ví dụ `@cache` không giới hạn. Sai thường gặp: đổ lỗi cho `gc`.
5. Chỉ tính các con trỏ, chưa tính bản thân các chuỗi.
6. `is` so danh tính, phụ thuộc cách cài đặt dùng chung số nhỏ. So giá trị phải dùng `==`.
7. `weakref.WeakValueDictionary`.
8. Không biết nó chạy lúc nào, nhất là khi có vòng tham chiếu hoặc lúc chương trình tắt. Dùng `with`.

</details>
