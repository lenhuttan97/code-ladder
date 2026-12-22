---
title: ""Garbage collection: ai còn với tới được thì sống""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L4-master/052-jvm-architecture
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/
  - https://docs.oracle.com/en/java/javase/21/gctuning/introduction-garbage-collection-tuning.html
  - https://docs.oracle.com/en/java/javase/21/gctuning/available-collectors.html
video:
  youtube: null
  tiktok: null
---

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

`Reachable.java`:

```java
import java.lang.ref.WeakReference;

public class Reachable {
    static class Node {
        Node other;
    }

    static boolean collected(WeakReference<?> reference) throws InterruptedException {
        for (int attempt = 0; attempt < 50 && reference.get() != null; attempt++) {
            System.gc();
            Thread.sleep(10);
        }
        return reference.get() == null;
    }

    public static void main(String[] args) throws InterruptedException {
        Node kept = new Node();
        System.out.println("still used, collected: " + (new WeakReference<>(kept).get() == null));

        Node a = new Node();
        Node b = new Node();
        a.other = b;
        b.other = a;
        WeakReference<Node> watchA = new WeakReference<>(a);
        a = null;
        System.out.println("b still leads to a, collected: " + (b.other == null));
        b = null;
        System.out.println("a cycle nobody reaches, collected: " + collected(watchA));
        System.out.println(kept.other);
    }
}
```

```
still used, collected: false
b still leads to a, collected: false
a cycle nobody reaches, collected: true
null
```

`WeakReference` cho phép nhìn object mà không giữ nó sống.

1. `kept` còn được dùng ở dòng cuối nên còn sống.
2. Bỏ `a` đi, nhưng từ `b` vẫn đi tới được nó.
3. Bỏ nốt `b`: hai object trỏ lẫn nhau, không ai từ gốc tới được. Cả hai bị dọn. Đây là chỗ khác với cách đếm tham chiếu.

`System.gc()` chỉ là lời đề nghị, nên ví dụ phải thử vài lần. Đừng gọi nó trong code thật.

## Hai GB trong heap 64 MB

`Generations.java`:

```java
// Run with: java -Xmx64m -Xmn24m -XX:+UseSerialGC Generations
import java.lang.management.GarbageCollectorMXBean;
import java.lang.management.ManagementFactory;

public class Generations {
    public static void main(String[] args) {
        long bytes = 0;
        for (int request = 0; request < 200_000; request++) {
            byte[] temporary = new byte[10_000];
            bytes += temporary.length;
        }
        System.out.println("allocated " + bytes / 1_000_000 + " MB in a 64 MB heap");
        for (GarbageCollectorMXBean collector : ManagementFactory.getGarbageCollectorMXBeans()) {
            String often = collector.getCollectionCount() > 20 ? "many times" : collector.getCollectionCount() + " times";
            System.out.println(collector.getName() + ": " + often);
        }
    }
}
```

```
allocated 2000 MB in a 64 MB heap
Copy: many times
MarkSweepCompact: 0 times
```

Chương trình tạo 2000 MB dữ liệu tạm trong heap 64 MB mà không sao. Vùng trẻ (`Copy`) được dọn nhiều lần; vùng già (`MarkSweepCompact`) không cần dọn lần nào, vì không object nào sống đủ lâu để sang đó. Kết luận: tạo object sống ngắn là rẻ, đừng viết code vòng vèo để tránh.

## Cùng làm (We Do): cache làm hết bộ nhớ

`CacheLeak.java`:

```java
// Run with: java -Xmx32m CacheLeak
import java.util.HashMap;
import java.util.Map;

public class CacheLeak {
    static final Map<Integer, byte[]> REPORTS = new HashMap<>();

    static byte[] report(int orderId) {
        return REPORTS.computeIfAbsent(orderId, id -> new byte[100_000]);
    }

    public static void main(String[] args) {
        try {
            for (int orderId = 0; orderId < 1_000; orderId++) {
                report(orderId);
            }
        } catch (OutOfMemoryError error) {
            boolean manyKept = REPORTS.size() > 100;
            REPORTS.clear();
            System.out.println(error + ", more than 100 reports kept: " + manyKept);
        }
    }
}
```

```
java.lang.OutOfMemoryError: Java heap space, more than 100 reports kept: true
```

GC chạy liên tục mà không dọn được gì. Trả lời:

```
Gốc nào giữ các byte[] sống?      ____
Vì sao GC không giúp được?        ____
Sửa thế nào mà vẫn có cache?      ____
```

Đáp án: trường `static REPORTS`; mọi mảng đều còn với tới được qua map; giới hạn số phần tử:

`BoundedCache.java`:

```java
// Run with: java -Xmx32m BoundedCache
import java.util.LinkedHashMap;
import java.util.Map;

public class BoundedCache {
    static <K, V> Map<K, V> lru(int limit) {
        return new LinkedHashMap<>(16, 0.75f, true) {
            @Override
            protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
                return size() > limit;
            }
        };
    }

    public static void main(String[] args) {
        Map<Integer, byte[]> reports = lru(100);
        for (int orderId = 0; orderId < 1_000; orderId++) {
            reports.computeIfAbsent(orderId, id -> new byte[100_000]);
        }
        System.out.println("kept " + reports.size() + " of 1000 reports");

        Map<String, Integer> small = lru(2);
        small.put("tea", 1);
        small.put("milk", 2);
        small.get("tea");
        small.put("cake", 3);
        System.out.println(small.keySet());
    }
}
```

```
kept 100 of 1000 reports
[tea, cake]
```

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

`ListenerLeak.java`:

```java
import java.util.ArrayList;
import java.util.List;

public class ListenerLeak {
    static class PriceFeed {
        private final List<Runnable> listeners = new ArrayList<>();

        AutoCloseable subscribe(Runnable listener) {
            listeners.add(listener);
            return () -> listeners.remove(listener);
        }

        int listenerCount() {
            return listeners.size();
        }
    }

    record Screen(byte[] pixels) {
        void refresh() {
            pixels[0]++;
        }
    }

    @SuppressWarnings("try")
    public static void main(String[] args) throws Exception {
        PriceFeed feed = new PriceFeed();
        for (int visit = 0; visit < 100; visit++) {
            Screen screen = new Screen(new byte[1_000]);
            feed.subscribe(screen::refresh);
        }
        System.out.println("screens kept alive: " + feed.listenerCount());

        PriceFeed fixed = new PriceFeed();
        for (int visit = 0; visit < 100; visit++) {
            Screen screen = new Screen(new byte[1_000]);
            try (AutoCloseable subscription = fixed.subscribe(screen::refresh)) {
                screen.refresh();
            }
        }
        System.out.println("after closing them: " + fixed.listenerCount());
    }
}
```

```
screens kept alive: 100
after closing them: 0
```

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
