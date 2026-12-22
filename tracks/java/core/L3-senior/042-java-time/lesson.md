---
title: "java.time: ngày của lịch, thời điểm của đồng hồ"
track: java/core
level: L3
prereqs:
  - tracks/java/core/L0-beginner/003-variables-and-types
  - tracks/java/core/L3-senior/038-solid-principles
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/package-summary.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/format/DateTimeFormatter.html
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/ZonedDateTime.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng kiểu giữa `LocalDate`, `LocalDateTime`, `ZonedDateTime`, `Instant`.
2. Cộng ngày, tính khoảng cách, đọc và in theo định dạng Việt Nam.
3. Đổi múi giờ và giải thích vì sao "một ngày" không phải lúc nào cũng 24 giờ.
4. Viết code phụ thuộc thời gian mà vẫn test được.

# Giải thích

"9 giờ sáng 1 tháng 12" là lúc nào? Ở Hà Nội và London là hai thời điểm cách nhau 7 tiếng. `java.time` có kiểu riêng cho từng nghĩa:

| Kiểu | Nghĩa | Ví dụ dùng |
|---|---|---|
| `LocalDate` | Một ngày trên lịch | Sinh nhật, hạn nộp |
| `LocalTime` | Giờ trên đồng hồ treo tường | Giờ mở cửa |
| `LocalDateTime` | Ngày và giờ, **không** múi giờ | Hẹn trong một thành phố |
| `ZonedDateTime` | Ngày, giờ và múi giờ | Chuyến bay, họp quốc tế |
| `Instant` | Một điểm trên dòng thời gian (UTC) | Log, thời điểm tạo đơn |

Hai kiểu cho khoảng cách: `Period` tính bằng năm, tháng, ngày; `Duration` tính bằng giờ, phút, giây.

Quy tắc hay dùng: **lưu** việc đã xảy ra bằng `Instant`, **hiện** bằng múi giờ của người xem.

Mọi kiểu đều bất biến: `plusDays` trả về đối tượng mới. Tránh `java.util.Date` và `SimpleDateFormat` cũ.

# Ví dụ

## Ví dụ mẫu (I Do)

```java
import java.time.DayOfWeek;
import java.time.Duration;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.Period;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;
import java.time.temporal.TemporalAdjusters;

public class Demo {
    public static void main(String[] args) {
        LocalDate order = LocalDate.of(2026, 1, 31);
        System.out.println(order.plusMonths(1) + " " + order.plusDays(30));
        System.out.println(ChronoUnit.DAYS.between(order, LocalDate.of(2026, 12, 25)) + " days");
        System.out.println(Period.between(LocalDate.of(1998, 5, 20), order).getYears() + " years old");
        System.out.println(order.with(TemporalAdjusters.next(DayOfWeek.MONDAY)));

        DateTimeFormatter vietnamese = DateTimeFormatter.ofPattern("dd/MM/uuuu HH:mm");
        LocalDateTime meeting = LocalDateTime.parse("25/12/2026 14:30", vietnamese);
        System.out.println(meeting + " -> " + meeting.format(vietnamese));

        ZonedDateTime hanoi = meeting.atZone(ZoneId.of("Asia/Ho_Chi_Minh"));
        System.out.println("Hanoi  " + hanoi);
        System.out.println("London " + hanoi.withZoneSameInstant(ZoneId.of("Europe/London")));
        System.out.println("UTC    " + hanoi.toInstant());
        System.out.println(Duration.between(meeting, meeting.plusMinutes(95)));
    }
}
```

```
2026-02-28 2026-03-02
328 days
27 years old
2026-02-02
2026-12-25T14:30 -> 25/12/2026 14:30
Hanoi  2026-12-25T14:30+07:00[Asia/Ho_Chi_Minh]
London 2026-12-25T07:30Z[Europe/London]
UTC    2026-12-25T07:30:00Z
PT1H35M
```

- 31/1 cộng một tháng là 28/2: Java lùi về ngày cuối tháng. Cộng 30 ngày là việc khác, ra 2/3.
- Mẫu dùng `uuuu` cho năm, `MM` cho tháng, `mm` cho phút.
- `withZoneSameInstant` giữ nguyên thời điểm, đổi cách ghi. `2026-12-25T07:30:00Z` là cùng lúc đó theo UTC.
- `PT1H35M` là cách ghi chuẩn của 1 giờ 35 phút.

### Ngày có 23 giờ

Nhiều nước chỉnh đồng hồ vào mùa hè. Việt Nam không làm vậy, nhưng khách hàng của bạn có thể ở New York:

```java
import java.time.Duration;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;

public class DaylightSaving {
    public static void main(String[] args) {
        ZoneId newYork = ZoneId.of("America/New_York");
        ZonedDateTime saturday = ZonedDateTime.of(LocalDateTime.of(2026, 3, 7, 9, 0), newYork);
        System.out.println("plusDays(1):   " + saturday.plusDays(1));
        System.out.println("plusHours(24): " + saturday.plusHours(24));
        System.out.println("that day has " + Duration.between(
                saturday.plusDays(1).toLocalDate().atStartOfDay(newYork),
                saturday.plusDays(2).toLocalDate().atStartOfDay(newYork)).toHours() + " hours");
        System.out.println("02:30 does not exist: " + LocalDateTime.of(2026, 3, 8, 2, 30).atZone(newYork));
    }
}
```

```
plusDays(1):   2026-03-08T09:00-04:00[America/New_York]
plusHours(24): 2026-03-08T10:00-04:00[America/New_York]
that day has 23 hours
02:30 does not exist: 2026-03-08T03:30-04:00[America/New_York]
```

"Cùng giờ ngày mai" và "24 giờ nữa" là hai câu hỏi khác nhau. Lịch hẹn cần câu đầu, hết hạn token cần câu sau.

## Cùng làm (We Do): phiên đăng nhập hết hạn

```java
record Session(____ createdAt, ____ lifetime) {
    boolean isExpired(Clock clock) {
        return !Instant.now(____).isBefore(createdAt.plus(lifetime));
    }
}
```

Gợi ý: đăng nhập là một thời điểm, 30 phút là một khoảng. Vì sao không gọi `Instant.now()`?

Đáp án (`WeDo.java`):

```java
import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneOffset;

public class WeDo {
    record Session(Instant createdAt, Duration lifetime) {
        boolean isExpired(Clock clock) {
            return !Instant.now(clock).isBefore(createdAt.plus(lifetime));
        }
    }

    public static void main(String[] args) {
        Instant start = Instant.parse("2026-12-01T09:00:00Z");
        Session session = new Session(start, Duration.ofMinutes(30));
        for (int minutes : new int[] {0, 29, 30}) {
            Clock clock = Clock.fixed(start.plus(Duration.ofMinutes(minutes)), ZoneOffset.UTC);
            System.out.println(minutes + " min: expired " + session.isExpired(clock));
        }
    }
}
```

```
0 min: expired false
29 min: expired false
30 min: expired true
```

Test ở đúng phút 30 là nơi hay sai. `Clock.fixed` cho ta đứng ở bất kỳ thời điểm nào.

## Tự làm (You Do)

1. `addWorkingDays(from, days, holidays)`: cộng ngày làm việc, bỏ cuối tuần và ngày lễ.
2. `monthly(first, count)`: các ngày thu tiền hằng tháng, bắt đầu 31/1. Tháng 3 phải là 31, không phải 28.
3. `startOfDay(now, zone)`: thời điểm bắt đầu "hôm nay" tại cửa hàng.

Lời giải (`YouDo.java`):

```java
import java.time.DayOfWeek;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.ZoneId;
import java.util.EnumSet;
import java.util.List;
import java.util.Set;
import java.util.stream.Stream;

public class YouDo {
    private static final Set<DayOfWeek> WEEKEND = EnumSet.of(DayOfWeek.SATURDAY, DayOfWeek.SUNDAY);

    /** Exercise 1: skip weekends and holidays. */
    static LocalDate addWorkingDays(LocalDate from, int days, Set<LocalDate> holidays) {
        LocalDate date = from;
        for (int left = days; left > 0; ) {
            date = date.plusDays(1);
            if (!WEEKEND.contains(date.getDayOfWeek()) && !holidays.contains(date)) {
                left--;
            }
        }
        return date;
    }

    /** Exercise 2: always count from the first date, or 31 Jan drifts to the 28th for ever. */
    static List<LocalDate> monthly(LocalDate first, int count) {
        return Stream.iterate(0, i -> i + 1).limit(count).map(first::plusMonths).toList();
    }

    /** Exercise 3: the start of "today" depends on where the shop is. */
    static Instant startOfDay(Instant now, ZoneId zone) {
        return now.atZone(zone).toLocalDate().atTime(LocalTime.MIN).atZone(zone).toInstant();
    }

    public static void main(String[] args) {
        LocalDate thursday = LocalDate.of(2026, 12, 24);
        System.out.println(addWorkingDays(thursday, 2, Set.of(LocalDate.of(2026, 12, 25))));
        System.out.println(monthly(LocalDate.of(2026, 1, 31), 4));
        Instant now = Instant.parse("2026-12-01T18:00:00Z");
        System.out.println(startOfDay(now, ZoneId.of("Asia/Ho_Chi_Minh")) + " " + startOfDay(now, ZoneId.of("UTC")));
    }
}
```

```
2026-12-29
[2026-01-31, 2026-02-28, 2026-03-31, 2026-04-30]
2026-12-01T17:00:00Z 2026-12-01T00:00:00Z
```

Bài 3: lúc 18 giờ UTC, ở Việt Nam đã sang ngày 2/12, nên "hôm nay" bắt đầu lúc 17 giờ UTC. Báo cáo "doanh thu hôm nay" tính theo UTC sẽ lệch 7 tiếng.

# Lỗi hay gặp

## 1. Bỏ quên kết quả

```java
import java.time.LocalDate;

public class MisconceptionIgnoredResult {
    public static void main(String[] args) {
        LocalDate due = LocalDate.of(2026, 12, 1);
        due.plusDays(7);
        System.out.println(due);
        due = due.plusDays(7);
        System.out.println(due);
    }
}
```

```
2026-12-01
2026-12-08
```

Vì sao: đối tượng bất biến, `plusDays` không sửa `due`.

## 2. `YYYY` thay cho `uuuu`, và ngày không có thật

```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.time.format.ResolverStyle;
import java.util.Locale;

public class MisconceptionWeekYear {
    public static void main(String[] args) {
        LocalDate lastDays = LocalDate.of(2026, 12, 28);
        System.out.println(lastDays.format(DateTimeFormatter.ofPattern("YYYY-MM-dd", Locale.US)));
        System.out.println(lastDays.format(DateTimeFormatter.ofPattern("uuuu-MM-dd", Locale.US)));

        DateTimeFormatter smart = DateTimeFormatter.ofPattern("dd/MM/uuuu");
        System.out.println(LocalDate.parse("31/02/2026", smart));
        try {
            LocalDate.parse("31/02/2026", smart.withResolverStyle(ResolverStyle.STRICT));
        } catch (DateTimeParseException error) {
            System.out.println(error.getMessage());
        }
    }
}
```

```
2027-12-28
2026-12-28
2026-02-28
Text '31/02/2026' could not be parsed: Invalid date 'FEBRUARY 31'
```

Vì sao: `YYYY` là năm **của tuần**. Tuần chứa 1/1/2027 được tính cho 2027, nên cuối tháng 12 in ra năm sau. Lỗi này chỉ lộ vài ngày mỗi năm.

Dòng thứ ba: mặc định, 31/02 được âm thầm đổi thành 28/02. Dữ liệu người dùng nhập nên dùng `ResolverStyle.STRICT`, và chế độ này cần `uuuu`.

## 3. Lưu `LocalDateTime` cho việc đã xảy ra

Máy chủ đổi múi giờ, hoặc có thêm máy ở nước khác, là không còn biết `2026-12-01T09:00` thật ra là lúc nào.

Sửa: `Instant`. Với hẹn **tương lai** ở một thành phố, lưu giờ địa phương kèm mã vùng như `Asia/Ho_Chi_Minh`, vì luật giờ mùa hè có thể thay đổi.

# Tóm tắt

- Ngày trên lịch, giờ treo tường và thời điểm là ba khái niệm khác nhau.
- Việc đã xảy ra lưu `Instant`; hiện theo múi giờ người xem.
- `Period` cho lịch, `Duration` cho đồng hồ.
- Mẫu định dạng: `dd/MM/uuuu HH:mm`.
- Nhận `Clock` từ ngoài để test được.

Bài tiếp theo: `043-logging`, để chương trình kể lại nó đã làm gì.
