---
title: "Regex trong Java: mô tả hình dạng của chuỗi"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L1-junior/011-methods
  - tracks/java/core/L0-beginner/006-strings
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Matcher.html
  - https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết mẫu có nhóm đặt tên và lấy từng phần ra.
2. Chọn đúng giữa `matches` và `find`.
3. Tìm, thay thế và lấy mọi kết quả bằng `Pattern`, `Matcher`.
4. Nhận ra mẫu có thể chạy rất lâu và viết lại.

# Giải thích

`contains`, `startsWith` tìm chuỗi **cố định**. Muốn tìm "10 chữ số liền nhau" hay "ngày dạng 2026-12-01" thì cần mô tả **hình dạng**. Đó là biểu thức chính quy (regex).

## Bảng ký hiệu tối thiểu

| Viết | Nghĩa | Viết | Nghĩa |
|---|---|---|---|
| `\d` | một chữ số | `*` | 0 lần trở lên |
| `\w` | chữ không dấu, số, `_` | `+` | 1 lần trở lên |
| `\s` | khoảng trắng | `?` | 0 hoặc 1 lần |
| `.` | ký tự bất kỳ | `{2,4}` | từ 2 tới 4 lần |
| `[abc]` | một trong ba | `(...)` | nhóm |
| `[^,]` | khác dấu phẩy | `(?<ten>...)` | nhóm có tên |

Trong chuỗi Java, mỗi `\` phải viết thành `\\`: `"\\d+"`.

## Pattern và Matcher

`Pattern` là mẫu đã biên dịch, dùng lại được; để làm hằng `static final`. `Matcher` gắn mẫu đó với một chuỗi cụ thể và giữ vị trí đang tìm.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đọc một dòng log

```java
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class Demo {
    private static final Pattern LOG_LINE =
            Pattern.compile("(?<date>\\d{4}-\\d{2}-\\d{2}) (?<level>INFO|WARN|ERROR) (?<text>.+)");

    public static void main(String[] args) {
        Matcher line = LOG_LINE.matcher("2026-12-01 ERROR payment failed for order 42");
        if (line.matches()) {
            System.out.println(line.group("level") + " | " + line.group("text"));
        }

        Matcher numbers = Pattern.compile("\\d+").matcher("order 42, 3 items");
        while (numbers.find()) {
            System.out.println(numbers.group() + " at " + numbers.start());
        }

        System.out.println("0901 234 567".replaceAll("\\s+", ""));
        System.out.println("2026-12-01".replaceAll("(\\d+)-(\\d+)-(\\d+)", "$3/$2/$1"));
    }
}
```

```
ERROR | payment failed for order 42
42 at 6
3 at 10
0901234567
01/12/2026
```

- Phải gọi `matches()` hoặc `find()` trước khi gọi `group`.
- Mỗi lần `find()` tìm kết quả kế tiếp.
- `$3` trong chuỗi thay thế là nhóm thứ ba.

### `matches` hay `find`?

```java
import java.util.regex.Pattern;

public class MatchesOrFind {
    public static void main(String[] args) {
        Pattern digits = Pattern.compile("\\d{10}");
        for (String text : new String[] {"0901234567", "call 0901234567 now", "09012345678"}) {
            System.out.println(text + ": matches=" + digits.matcher(text).matches() + ", find=" + digits.matcher(text).find());
        }
    }
}
```

```
0901234567: matches=true, find=true
call 0901234567 now: matches=false, find=true
09012345678: matches=false, find=true
```

`matches` đòi **cả chuỗi** khớp, dùng để kiểm tra dữ liệu. `find` tìm **ở đâu đó** bên trong, dùng để trích. Dòng cuối: `find` chấp nhận số 11 chữ số, vì 10 chữ số đầu đã khớp.

### Tham lam và dừng sớm

```java
public class Greedy {
    public static void main(String[] args) {
        String html = "<b>một</b> và <b>hai</b>";
        System.out.println(html.replaceAll("<b>(.*)</b>", "[$1]"));
        System.out.println(html.replaceAll("<b>(.*?)</b>", "[$1]"));
        System.out.println(html.replaceAll("<b>([^<]*)</b>", "[$1]"));
    }
}
```

```
[một</b> và <b>hai]
[một] và [hai]
[một] và [hai]
```

`.*` ăn nhiều nhất có thể, tới tận `</b>` cuối cùng. `.*?` ăn ít nhất. Cách thứ ba nói thẳng điều ta muốn, "không chứa `<`", vừa rõ vừa nhanh. Với HTML thật thì dùng thư viện phân tích HTML.

## Cùng làm (We Do): tìm giá tiền

Tìm giá như `1.250.000đ` hoặc `500 VND` trong một câu. Điền chỗ trống:

```java
Pattern.compile("(?<amount>\\d{1,3}(?:____\\d{3})____)\\s?(?:đ|VND)");
...
if (!matcher.____()) return Optional.empty();
```

Gợi ý: dấu chấm trong regex nghĩa là gì, và làm sao để nó chỉ là dấu chấm? Có thể có bao nhiêu nhóm ba chữ số?

Đáp án (`WeDo.java`):

```java
import java.util.Optional;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class WeDo {
    private static final Pattern PRICE = Pattern.compile("(?<amount>\\d{1,3}(?:\\.\\d{3})*)\\s?(?:đ|VND)");

    static Optional<Integer> findPrice(String text) {
        Matcher matcher = PRICE.matcher(text);
        if (!matcher.find()) {
            return Optional.empty();
        }
        return Optional.of(Integer.parseInt(matcher.group("amount").replace(".", "")));
    }

    public static void main(String[] args) {
        System.out.println(findPrice("Giá 1.250.000đ, đã gồm thuế"));
        System.out.println(findPrice("chỉ 500 VND"));
        System.out.println(findPrice("liên hệ"));
    }
}
```

```
Optional[1250000]
Optional[500]
Optional.empty
```

`(?:...)` là nhóm để gom, không để lấy ra.

## Tự làm (You Do)

1. `hashtags(text)`: lấy mọi hashtag, kể cả có dấu tiếng Việt.
2. `hideCards(text)`: che số thẻ 16 chữ số, giữ 4 số đầu và 4 số cuối, không đụng tới dãy 17 chữ số.
3. `fill(template, values)`: thay `{name}` bằng giá trị; tên lạ thì để nguyên. Giá trị có dấu `$` thì sao?

Lời giải (`YouDo.java`):

```java
import java.util.List;
import java.util.regex.MatchResult;
import java.util.regex.Pattern;

public class YouDo {
    private static final Pattern HASHTAG = Pattern.compile("#([\\p{L}\\d_]+)");
    private static final Pattern CARD = Pattern.compile("\\b(\\d{4})[ -]?\\d{4}[ -]?\\d{4}[ -]?(\\d{4})\\b");
    private static final Pattern PLACEHOLDER = Pattern.compile("\\{(\\w+)}");

    static List<String> hashtags(String text) {
        return HASHTAG.matcher(text).results().map(result -> result.group(1)).toList();
    }

    static String hideCards(String text) {
        return CARD.matcher(text).replaceAll("$1 **** **** $2");
    }

    static String fill(String template, java.util.Map<String, String> values) {
        return PLACEHOLDER.matcher(template).replaceAll((MatchResult found) ->
                java.util.regex.Matcher.quoteReplacement(values.getOrDefault(found.group(1), found.group())));
    }

    public static void main(String[] args) {
        System.out.println(hashtags("Học #java và #LậpTrình mỗi ngày # "));
        System.out.println(hideCards("Thẻ 4111 1111 1111 1234, mã 12345678901234567"));
        System.out.println(fill("Chào {name}, bạn nợ {amount} {unit}", java.util.Map.of("name", "Lan", "amount", "$5")));
    }
}
```

```
[java, LậpTrình]
Thẻ 4111 **** **** 1234, mã 12345678901234567
Chào Lan, bạn nợ $5 {unit}
```

Bài 3 cần `quoteReplacement`: trong chuỗi thay thế, `$5` nghĩa là "nhóm số 5" và sẽ báo lỗi.

# Lỗi hay gặp

## 1. Quên nhân đôi dấu `\`

```
BrokenEscape.java:3: error: illegal escape character
        System.out.println("12".matches("\d+"));
                                          ^
1 error
error: compilation failed
```

Vì sao: `\d` không phải ký tự đặc biệt của **chuỗi** Java. Trình biên dịch đọc chuỗi trước, regex đọc sau.

## 2. `split(".")` trả mảng rỗng

```java
import java.util.Arrays;
import java.util.regex.Pattern;

public class MisconceptionSplit {
    public static void main(String[] args) {
        System.out.println(Arrays.toString("1.5.38".split(".")));
        System.out.println(Arrays.toString("1.5.38".split("\\.")));
        System.out.println(Arrays.toString("a|b".split(Pattern.quote("|"))));
        System.out.println(Arrays.toString("a,b,,".split(",")) + " " + Arrays.toString("a,b,,".split(",", -1)));
    }
}
```

```
[]
[1, 5, 38]
[a, b]
[a, b] [a, b, , ]
```

Vì sao: `split` nhận regex, và `.` khớp mọi ký tự. Dòng cuối: mặc định `split` bỏ các phần rỗng ở cuối, nên file CSV thiếu cột cuối bị đọc sai; thêm `-1` để giữ.

Sửa: `\\.` hoặc `Pattern.quote(".")`.

## 3. `[a-zA-Z]` với tiếng Việt

```java
import java.util.regex.Pattern;

public class Vietnamese {
    public static void main(String[] args) {
        String name = "Trần Thị Đào";
        System.out.println(name.matches("[a-zA-Z ]+") + " " + name.matches("[\\p{L} ]+"));
        System.out.println(Pattern.compile("đào", Pattern.CASE_INSENSITIVE).matcher(name).find());
        System.out.println(Pattern.compile("đào", Pattern.CASE_INSENSITIVE | Pattern.UNICODE_CASE).matcher(name).find());
    }
}
```

```
false true
false
true
```

Sửa: `\\p{L}` là chữ cái của mọi ngôn ngữ. Không phân biệt hoa thường với chữ có dấu cần thêm `UNICODE_CASE`.

## 4. Mẫu chạy quá lâu

`MeasureBacktracking.java` dùng hai mẫu để đọc 5 cột cách nhau bằng dấu phẩy, trên chuỗi **không** khớp:

```java
import java.util.regex.Pattern;

public class MeasureBacktracking {
    static double millis(Pattern pattern, String text) {
        long start = System.nanoTime();
        pattern.matcher(text).matches();
        return (System.nanoTime() - start) / 1e6;
    }

    public static void main(String[] args) {
        Pattern slow = Pattern.compile("(.*),(.*),(.*),(.*),(.*);");
        Pattern fast = Pattern.compile("([^,]*),([^,]*),([^,]*),([^,]*),([^,]*);");
        for (int size : new int[] {25, 50, 100}) {
            String text = ",".repeat(size);
            System.out.printf("%3d commas: slow %8.2f ms, fast %.2f ms%n", size, millis(slow, text), millis(fast, text));
        }
    }
}
```

```
 25 commas: slow     6.72 ms, fast 0.06 ms
 50 commas: slow    23.56 ms, fast 0.13 ms
100 commas: slow   691.08 ms, fast 0.05 ms
```

Vì sao: mỗi `.*` cũng khớp được dấu phẩy, nên khi thất bại, Java thử mọi cách chia. Chuỗi dài gấp đôi, thời gian gấp hàng chục lần. Kẻ xấu gửi một chuỗi như vậy là chiếm trọn một luồng; cách tấn công này gọi là **ReDoS**.

Sửa: dùng `[^,]*` để chỉ có một cách chia, và giới hạn độ dài đầu vào trước khi so.

# Tóm tắt

- `matches` cho kiểm tra, `find` cho trích.
- Đặt tên nhóm bằng `(?<ten>...)`; `Pattern` để `static final`.
- Trong chuỗi Java viết `\\d`; `split` và `replaceAll` đều nhận regex.
- Chữ có dấu dùng `\\p{L}`.
- Tránh nhiều `.*` cạnh nhau; nói rõ ký tự nào không được có.

Bài tiếp theo: `042-java-time`, ngày, giờ và múi giờ.
