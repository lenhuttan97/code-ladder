title: "Garbage collection: ai còn với tới được thì sống"
+ https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html
+ https://docs.oracle.com/en/java/javase/21/gctuning/available-collectors.html

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích khi nào một object được phép dọn, kể cả khi có vòng tham chiếu.
2. Nêu vì sao object sống ngắn thì rẻ.
3. Nhận ra ba dạng rò rỉ thường gặp trong Java và sửa.
4. Chọn bộ dọn rác theo nhu cầu thay vì theo tin đồn.

# Giải thích

Bài 052 đặt mọi object lên heap. Bạn gọi `new` mà không bao giờ gọi "xóa". **Bộ dọn rác** (garbage collector, GC) làm việc đó. Câu hỏi là: dựa vào đâu nó biết object nào không còn cần?

## Với tới được

GC bắt đầu từ các **gốc**: biến cục bộ trên stack của mọi thread, trường `static`, và vài nguồn nội bộ. Từ đó đi theo mọi tham chiếu. Object nào đi tới được thì sống. Phần còn lại là rác, kể cả khi chúng trỏ lẫn nhau.

GC không biết bạn **còn cần** object hay không. Nó chỉ biết còn **với tới** hay không. Rò rỉ trong Java nằm đúng ở khoảng cách giữa hai chuyện đó.

## Phần lớn object chết trẻ

Chuỗi tạm, iterator, DTO của một yêu cầu: hầu hết chết ngay sau khi tạo. Vì vậy heap thường chia thành **vùng trẻ** và **vùng già**. Vùng trẻ được dọn thường xuyên. Chi phí của lần dọn này phụ thuộc vào số object **còn sống**, không phải số rác, nên rất nhanh. Object sống qua vài lần dọn được chuyển sang vùng già.

# Ví dụ

## Ví dụ mẫu (I Do): vòng tham chiếu không làm khó GC

@@code Reachable.java

@@out Reachable.java

`WeakReference` cho phép nhìn object mà không giữ nó sống.

1. `kept` còn được dùng ở dòng cuối nên còn sống.
2. Bỏ `a` đi, nhưng từ `b` vẫn đi tới được nó.
3. Bỏ nốt `b`: hai object trỏ lẫn nhau, không ai từ gốc tới được. Cả hai bị dọn. Đây là chỗ khác với cách đếm tham chiếu.

`System.gc()` chỉ là lời đề nghị, nên ví dụ phải thử vài lần. Đừng gọi nó trong code thật.

## Hai GB trong heap 64 MB

@@code Generations.java

@@out Generations.java

Chương trình tạo 2000 MB dữ liệu tạm trong heap 64 MB mà không sao. Vùng trẻ (`Copy`) được dọn nhiều lần; vùng già (`MarkSweepCompact`) không cần dọn lần nào, vì không object nào sống đủ lâu để sang đó. Kết luận: tạo object sống ngắn là rẻ, đừng viết code vòng vèo để tránh.

## Cùng làm (We Do): cache làm hết bộ nhớ

@@code CacheLeak.java

@@out CacheLeak.java

GC chạy liên tục mà không dọn được gì. Trả lời:

```
Gốc nào giữ các byte[] sống?      ____
Vì sao GC không giúp được?        ____
Sửa thế nào mà vẫn có cache?      ____
```

Đáp án: trường `static REPORTS`; mọi mảng đều còn với tới được qua map; giới hạn số phần tử:

@@code BoundedCache.java

@@out BoundedCache.java

`true` trong constructor nghĩa là sắp theo lần dùng gần nhất. Đọc `tea` rồi thêm `cake` thì `milk` bị đẩy ra. Cache thật còn cần thời hạn và an toàn giữa các thread; khi đó dùng thư viện.

## Chọn bộ dọn rác

| Bộ dọn | Hợp với |
|---|---|
| Serial | heap nhỏ, một nhân, container bé |
| Parallel | xử lý lô, cần tổng thời gian ngắn, chấp nhận dừng lâu hơn |
| G1 (mặc định trên máy đủ lớn) | phần lớn dịch vụ |
| ZGC | heap lớn, cần mỗi lần dừng rất ngắn |

Bắt đầu bằng mặc định. Bật log bằng `-Xlog:gc`, xem thời gian dừng, rồi mới nghĩ tới việc đổi.

## Tự làm (You Do)

1. Chạy `java -Xmx64m -Xlog:gc Generations.java | head`. Đọc một dòng: trước dọn bao nhiêu, sau dọn bao nhiêu, mất bao lâu?
2. Bỏ `-Xmx32m` của `CacheLeak`. Chương trình có lỗi không? Vậy rò rỉ đã hết chưa?
3. Tìm trong một dự án mọi `static` kiểu `Map` hoặc `List`. Cái nào chỉ thêm mà không bớt?

Bài 2: không lỗi, vì 1000 mảng chỉ chiếm 100 MB. Rò rỉ vẫn còn; tăng heap chỉ dời ngày sập.

# Lỗi hay gặp

## 1. Đăng ký mà không hủy

@@code ListenerLeak.java

@@out ListenerLeak.java

Vì sao: `feed` sống lâu và giữ danh sách; mỗi `screen::refresh` giữ cả màn hình đã đóng. Sửa: hủy đăng ký khi xong. `AutoCloseable` với `try` làm việc đó khó quên hơn.

## 2. `ThreadLocal` trong thread pool

Thread của pool sống mãi, nên giá trị gắn vào nó cũng vậy, và yêu cầu sau có thể đọc nhầm dữ liệu của yêu cầu trước. Sửa: gọi `remove()` trong `finally`.

## 3. Gán `null` khắp nơi "để giúp GC"

Biến cục bộ hết phạm vi thì tự nhiên không còn với tới. Gán `null` chỉ làm code rối. Ngoại lệ: phần tử đã bỏ khỏi một mảng do bạn tự quản lý.

## 4. Thấy bộ nhớ cao là kết luận rò rỉ

JVM giữ heap đã xin để dùng tiếp. Dấu hiệu đúng: mức bộ nhớ **sau mỗi lần dọn vùng già** cứ tăng dần. Sửa: xem log GC, rồi chụp heap dump khi mức đó đã cao (bài 055).

# Tóm tắt

- Object còn đi tới được từ gốc thì sống; vòng tham chiếu không quan trọng.
- Object chết trẻ gần như miễn phí.
- Rò rỉ là vẫn với tới được thứ không còn cần: cache không giới hạn, listener không hủy, `ThreadLocal`.
- Tăng heap không chữa rò rỉ.
- Dùng bộ dọn mặc định cho tới khi log GC nói khác.

Bài tiếp theo: `054-hashmap-internals`, cấu trúc dữ liệu hay giữ nhiều object nhất.
=====QUIZ
# Quiz: Garbage collection

Trả lời mà không mở lại bài.

1. GC quyết định object nào còn sống bằng cách nào?
2. Hai object trỏ lẫn nhau, không biến nào trỏ tới chúng. Có bị dọn không?
3. Vì sao dọn vùng trẻ nhanh dù ở đó có rất nhiều rác?
4. Chương trình tạo 2 GB object tạm trong heap 64 MB mà không lỗi. Giải thích.
5. "Java có GC nên không thể rò rỉ bộ nhớ." Phản bác bằng một ví dụ.
6. Dịch vụ hết bộ nhớ sau 5 ngày. Đồng nghiệp tăng `-Xmx` gấp đôi. Điều gì sẽ xảy ra?
7. Con số nào trong log GC cho thấy rò rỉ thật?
8. Vì sao không nên gọi `System.gc()` trong code?

<details><summary>Đáp án gợi ý</summary>

1. Đi từ các gốc (stack, trường static) theo mọi tham chiếu; object nào tới được thì sống.
2. Có. Không đi tới được từ gốc. Sai thường gặp: nghĩ chúng giữ nhau sống như trong cách đếm tham chiếu.
3. Chi phí phụ thuộc số object còn sống phải chuyển đi, thường rất ít.
4. Object tạm chết ngay, vùng trẻ được dọn nhiều lần và dùng lại.
5. Map `static` chỉ thêm không bớt: mọi phần tử vẫn với tới được.
6. Sập muộn hơn, khoảng gấp đôi thời gian. Nguyên nhân còn nguyên.
7. Lượng bộ nhớ còn lại sau mỗi lần dọn vùng già tăng dần theo thời gian.
8. Chỉ là lời đề nghị, có thể gây dừng lâu, và JVM biết lúc nào nên dọn hơn bạn.

</details>
