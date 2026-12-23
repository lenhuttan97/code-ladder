title: "Bên trong HashMap: bucket, va chạm và resize"
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashMap.html
+ https://github.com/openjdk/jdk/blob/jdk-21%2B35/src/java.base/share/classes/java/util/HashMap.java  # spread, load factor, trees

# Mục tiêu

Sau bài này, người học làm được:

1. Tính bucket của một khóa từ mã băm và số bucket.
2. Giải thích vì sao tra cứu trung bình O(1), và khi nào không còn đúng.
3. Mô tả resize và chọn kích thước ban đầu.
4. Sửa ba lỗi khóa: thiếu `hashCode`, khóa đổi được, mã băm kém.

# Giải thích

Bài 019 dùng `HashMap` như hộp đen. Giờ ta tự viết phần lõi của nó, đủ nhỏ để đọc hết trong mười phút.

## Từ khóa tới bucket

`HashMap` là một mảng các **bucket**. Để tìm chỗ cho khóa:

1. Gọi `hashCode()`.
2. Trộn nửa cao vào nửa thấp: `hash ^ (hash >>> 16)`. Bước sau chỉ dùng vài bit thấp, trộn để bit cao cũng có tiếng nói.
3. Lấy `hash & (số bucket - 1)`. Số bucket luôn là lũy thừa của 2 nên phép này bằng với chia lấy dư, và nhanh hơn.

## Va chạm

Hai khóa vào cùng bucket gọi là **va chạm**. Bucket giữ một chuỗi các mục; tìm thì đi dọc chuỗi, so mã băm trước rồi mới gọi `equals`.

`HashMap` thật còn đổi chuỗi quá dài (từ 8 mục, khi bảng đã có ít nhất 64 bucket) thành cây đỏ đen, để trường hợp xấu là O(log n) thay vì O(n).

## Resize

Số mục vượt **load factor** × số bucket (mặc định 0,75) thì mảng tăng gấp đôi và mọi mục được xếp lại.

# Ví dụ

## Ví dụ mẫu (I Do): phần lõi trong một class

@@code SimpleHashMap.java

Các quyết định:

1. `find` dùng chung cho `get` và `put`, nên quy tắc so khóa chỉ nằm ở một chỗ.
2. So `node.hash == hash` trước: so hai số nguyên rẻ hơn gọi `equals`.
3. Giữ `hash` trong mục để resize không phải gọi lại `hashCode`.
4. Kiểm tra khóa đã có **trước** khi resize, để ghi đè không làm bảng phình.

@@code Demo.java

@@out Demo.java

- `"Aa"` và `"BB"` có cùng `hashCode` là 2112. Đó là va chạm thật, hai chuỗi khác nhau.
- Mục thứ 13 vượt mức 12 (0,75 × 16), bảng tăng lên 32.
- `tea` chuyển từ bucket 1 sang 17, `milk` ở nguyên bucket 8. Khi bảng gấp đôi, mỗi mục hoặc ở yên hoặc dời đúng 16 ô, vì phép `&` chỉ nhìn thêm một bit.

## Mã băm kém thì O(1) biến mất

@@code BadHash.java

@@out BadHash.java

`hashCode` luôn trả 42 là **hợp lệ** theo quy định, và biến map thành danh sách liên kết. Chương trình vẫn đúng, chỉ chậm dần khi dữ liệu lớn lên.

## Cùng làm (We Do): khóa biến mất

@@code MutableKey.java

Điền dự đoán cho bốn dòng, rồi giải thích dòng thứ tư:

```
get: ____   containsKey: ____   size: ____   printed: ____
```

@@out MutableKey.java

Đáp án: mục vẫn nằm trong map, ở bucket tính từ mã băm **cũ**. Tra bằng khóa đã đổi thì tìm ở bucket khác. Mục đó không lấy ra được, không xóa được bằng khóa, và map giữ nó mãi: vừa sai vừa rò rỉ. Dùng khóa bất biến: `String`, số, `record` chỉ chứa giá trị bất biến.

## Tự làm (You Do)

1. Bảng 64 bucket chứa tối đa bao nhiêu mục trước khi resize? Cần chứa 10 000 mục mà không resize thì cần bao nhiêu bucket?
2. Viết `remove(K key)` cho `SimpleHashMap`. Nhớ trường hợp mục cần xóa đứng đầu chuỗi. Thêm vào test so với `HashMap` thật.
3. Viết hai chuỗi 4 ký tự có cùng `hashCode`. Gợi ý: ghép từ `"Aa"` và `"BB"`.

Lời giải: (1) 48; 16 384, vì 8192 × 0,75 chỉ được 6144. Từ Java 19 viết `HashMap.newHashMap(10_000)` cho gọn. (3) `"AaAa"`, `"AaBB"`, `"BBAa"`, `"BBBB"` đều trùng nhau.

# Lỗi hay gặp

## 1. Có `equals` mà thiếu `hashCode`

@@code MissingHashCode.java

@@out MissingHashCode.java

Vì sao: `hashCode` mặc định khác nhau giữa hai object, nên tra ở bucket khác trước khi kịp gọi `equals`. Sửa: viết cả hai, hoặc dùng `record`.

## 2. Dựa vào thứ tự duyệt của `HashMap`

Thứ tự theo bucket, và đổi khi resize. Test qua hôm nay, hỏng khi thêm một mục. Sửa: `LinkedHashMap` cho thứ tự thêm, `TreeMap` cho thứ tự khóa.

## 3. Nhiều thread cùng ghi vào một `HashMap`

Hai thread cùng resize có thể làm mất mục. Không có lỗi nào được ném ra. Sửa: `ConcurrentHashMap`, và dùng `merge` hoặc `computeIfAbsent` thay cho `get` rồi `put`.

## 4. "O(1) nên lúc nào cũng nhanh hơn"

Với vài phần tử, duyệt một mảng nhỏ có thể nhanh ngang. Và mỗi mục của `HashMap` là một object riêng, tốn bộ nhớ hơn mảng nhiều. Sửa: chọn theo thao tác cần làm, đo khi quan trọng.

# Tóm tắt

- Bucket = mã băm đã trộn `&` (số bucket − 1).
- Va chạm nối thành chuỗi; `HashMap` thật đổi chuỗi dài thành cây.
- Vượt 0,75 thì gấp đôi và xếp lại.
- `equals` và `hashCode` đi cùng nhau; khóa phải bất biến.
- O(1) là trung bình, với điều kiện mã băm rải đều.

Bài tiếp theo: `055-performance-profiling`, tìm xem chương trình chậm ở đâu.
=====QUIZ
# Quiz: Bên trong HashMap

Trả lời mà không mở lại bài.

1. Kể các bước từ khóa tới bucket.
2. Bảng 16 bucket, mã băm đã trộn là 35. Bucket nào? Sau khi tăng lên 32 thì sao?
3. Vì sao số bucket là lũy thừa của 2?
4. `hashCode` luôn trả về 1. Map có sai không? Có vấn đề gì?
5. `HashMap` mặc định resize ở mục thứ mấy?
6. Bạn đưa một `List` vào làm khóa rồi thêm phần tử vào `List` đó. Mô tả trạng thái của map.
7. Class có `equals` đúng nhưng `map.get(new Seat(7))` trả về `null`. Nguyên nhân và cách sửa?
8. Vì sao `map.put(k, map.get(k) + 1)` sai khi nhiều thread cùng chạy, kể cả với `ConcurrentHashMap`?

<details><summary>Đáp án gợi ý</summary>

1. `hashCode()`, trộn nửa cao vào nửa thấp, `&` với số bucket − 1.
2. 35 & 15 = 3; 35 & 31 = 3. Mục này ở nguyên chỗ.
3. Để thay phép chia lấy dư bằng `&`, và khi gấp đôi mỗi mục chỉ ở yên hoặc dời một khoảng cố định.
4. Vẫn đúng, nhưng mọi khóa vào một bucket nên tra cứu chậm dần theo số mục.
5. Mục thứ 13 (vượt 0,75 × 16 = 12).
6. Mục vẫn còn nhưng nằm ở bucket của mã băm cũ. Không tìm được bằng khóa, vẫn đếm trong `size`.
7. Thiếu `hashCode`, nên tra ở bucket khác. Viết `hashCode` khớp với `equals` hoặc dùng `record`.
8. Đọc và ghi là hai thao tác; thread khác chen giữa làm mất một lần tăng. Dùng `merge(k, 1, Integer::sum)`.

</details>
