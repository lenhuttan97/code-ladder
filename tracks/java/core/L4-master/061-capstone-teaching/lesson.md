---
title: ""Capstone: dạy lại một ý khó của Java""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L4-master/053-garbage-collection
  - tracks/java/core/L4-master/060-architecture-tradeoffs
status: verified
scene3d: null
sources:
  - https://dev.java/learn/
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-5.html#jls-5.1.7  # boxing conversion
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.21
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn một kết quả gây bất ngờ làm điểm vào bài giảng.
2. Dẫn người nghe từ ví dụ tới cơ chế, không ngược lại.
3. Dùng ví dụ thứ hai để kiểm tra người nghe hiểu cơ chế hay chỉ thuộc quy tắc.
4. Tự chấm và sửa bài giảng sau khi giảng thử.

# Giải thích

Track Java có 60 bài. Người mới không cần nghe hết, nhưng có vài hình dung sai theo họ rất lâu: `==` so nội dung, `String` tự đổi, truyền object là truyền "chính nó". Mỗi hình dung sai là một bài giảng tốt.

## Điểm vào: kết quả vô lý

Bài giảng dễ nhớ bắt đầu bằng một kết quả không thể tin được. Người nghe sẽ tự hỏi "tại sao", và bạn chỉ việc trả lời.

## Thứ tự

1. Cho xem code, bắt đoán.
2. Chạy. Kết quả vô lý.
3. Một cơ chế giải thích được **toàn bộ** kết quả.
4. Cách viết đúng.
5. Code khác, cùng cơ chế. Người nghe tự giải thích.

Nếu cơ chế của bạn chỉ giải thích được một nửa kết quả, người nghe sẽ thấy và mất tin tưởng.

# Ví dụ

## Ví dụ mẫu (I Do): 100 bằng 100, còn 1000 không bằng 1000

`CompareNumbers.java`:

```java
public class CompareNumbers {
    public static void main(String[] args) {
        Integer smallA = 100;
        Integer smallB = 100;
        Integer bigA = 1000;
        Integer bigB = 1000;
        System.out.println("100 == 100:       " + (smallA == smallB));
        System.out.println("1000 == 1000:     " + (bigA == bigB));
        System.out.println("equals:           " + bigA.equals(bigB));
    }
}
```

> "Hai dòng giống hệt nhau, chỉ khác con số. Bạn đoán in ra gì?"

*Ai cũng nói `true`, `true`.*

```
100 == 100:       true
1000 == 1000:     false
equals:           true
```

> "1000 không bằng 1000. Java hỏng à?"

*Để im lặng vài giây.*

> "Với object, `==` không hỏi 'có bằng nhau không'. Nó hỏi 'có phải **cùng một** object không'. `Integer` là object. Hai hộp cùng chứa số 1000 vẫn là hai hộp."

*Cơ chế thứ nhất. Người nghe sẽ hỏi ngay: thế sao 100 lại được?*

> "Java làm sẵn các hộp từ −128 tới 127 và dùng chung, vì số nhỏ hay gặp. Hai lần xin số 100 nhận được cùng một hộp."

*Phải nói phần này, nếu không kết quả đầu tiên không được giải thích.*

> "Vậy muốn hỏi nội dung thì dùng `equals`. Dòng thứ ba cho `true`."

**Kiểm tra** bằng code khác:

`CompareText.java`:

```java
public class CompareText {
    public static void main(String[] args) {
        String typed = new StringBuilder("te").append("a").toString();
        System.out.println(typed + " == tea:      " + (typed == "tea"));
        System.out.println(typed + ".equals(tea): " + typed.equals("tea"));
    }
}
```

> "Chuỗi này ghép lúc chạy. Dòng đầu in gì, vì sao?"

```
tea == tea:      false
tea.equals(tea): true
```

Người đáp "`false`, vì là hai object khác nhau" đã hiểu cơ chế. Người đáp "`true`, vì nội dung giống nhau" mới chỉ nhớ quy tắc cho `Integer`.

## Đoán câu hỏi tiếp theo

| Câu hỏi | Trả lời ngắn |
|---|---|
| "Thế `int` với `int`?" | `int` không phải object, `==` so giá trị, dùng được |
| "`Integer` so với `int`?" | hộp được mở ra, so giá trị |
| "Tôi thử `"tea" == "tea"` thì ra `true`?" | chuỗi viết thẳng trong code được dùng chung, giống hộp số 100 |

Câu cuối gần như chắc chắn có người hỏi. Chuẩn bị trước thì nó thành phần củng cố bài giảng thay vì làm bạn lúng túng.

## Cùng làm (We Do): chuỗi không chịu đổi

`Immutable.java`:

```java
public class Immutable {
    public static void main(String[] args) {
        String name = "lan";
        name.toUpperCase();
        System.out.println(name);
        name = name.toUpperCase();
        System.out.println(name);
    }
}
```

```
lan
LAN
```

Hoàn thành khung:

```
Người mới đoán dòng đầu:  ____
Cơ chế:                   String không ____; toUpperCase trả về ____
Cách viết đúng:           ____
Code kiểm tra:            ____
Câu hỏi sẽ gặp:           ____
```

Đáp án tham khảo: `LAN`; thay đổi được; một chuỗi mới; gán lại kết quả; `BigDecimal price; price.add(tax); System.out.println(price);` (cũng không đổi); "vì sao Java làm vậy?" với câu trả lời ngắn: để chuỗi dùng chung an toàn, làm khóa của `HashMap` mà không bị lạc như bài 054.

## Tự làm (You Do)

1. Chọn một chủ đề: truyền tham chiếu (052), khóa đổi được trong `HashMap` (054), `finally` chạy lúc nào, `List.of(...)` không cho thêm.
2. Viết ví dụ dưới 15 dòng có kết quả vô lý với người mới.
3. Viết lời giảng năm bước và bảng ba câu hỏi sẽ gặp.
4. Giảng cho một người. Ghi dự đoán của họ, câu họ hỏi, và câu trả lời ở phần kiểm tra.
5. Sửa bài giảng một lần rồi giảng cho người thứ hai.

Tiêu chí tự chấm:

- Cơ chế giải thích được mọi dòng output, không chỉ dòng gây bất ngờ.
- Không quá ba từ mới.
- Phần kiểm tra dùng kiểu dữ liệu khác với ví dụ đầu.
- Chạy lại lần nào cũng cho cùng output.

# Lỗi hay gặp

## 1. Giấu nửa khó

"Đừng dùng `==` với `Integer`, thế thôi." Người nghe thấy `100 == 100` ra `true` và nghĩ bạn nói quá. Sửa: giải thích cả hai dòng.

## 2. Mở đầu bằng heap, stack và autoboxing

Ba từ mới trước khi có lý do để quan tâm. Sửa: "hộp" là đủ cho lần đầu; tên gọi `autoboxing` đưa ra ở cuối, để họ tra cứu tiếp.

## 3. Dạy mẹo thay cho cơ chế

"`Integer` dưới 128 thì dùng `==` được." Câu này đúng và nguy hiểm: ai đó sẽ viết code dựa vào nó. Sửa: luôn kết bằng cách viết đúng cho mọi trường hợp.

## 4. Kiểm tra bằng câu hỏi có/không

"Vậy `==` có so nội dung không?" Đoán bừa cũng đúng một nửa. Sửa: đưa code, yêu cầu nói output **và** lý do.

# Tóm tắt

- Bắt đầu bằng kết quả vô lý, kết thúc bằng code chưa thấy.
- Một cơ chế phải giải thích hết output.
- Chuẩn bị trước ba câu hỏi người nghe sẽ đặt ra.
- Dạy cách viết đúng cho mọi trường hợp, không dạy ngoại lệ như một mẹo.

Đây là bài cuối của `java/core`. Đi tiếp với `java/spring` và `java/spring-boot`.
