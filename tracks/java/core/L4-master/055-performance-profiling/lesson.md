---
title: ""Công cụ profile cho JVM: JFR, heap dump, jcmd""
track: java/core
level: L4
prereqs:
  - tracks/java/core/L4-master/052-jvm-architecture
  - tracks/java/core/L4-master/053-garbage-collection
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/en/java/javase/21/troubleshoot/diagnostic-tools.html
  - https://docs.oracle.com/en/java/javase/21/jfapi/
  - https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html
  - https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html
  - https://github.com/openjdk/jmh  # micro-benchmarks
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghi một bản JFR và đọc phương thức nóng nhất bằng dòng lệnh.
2. Dùng `jcmd` để hỏi một tiến trình đang chạy: đang làm gì, giữ những gì.
3. Chọn đúng công cụ cho CPU, bộ nhớ và chờ đợi.
4. Giải thích vì sao đo bằng `System.nanoTime` một lần là không đủ.

# Giải thích

Bài 052 cho thấy cùng một phương thức nhanh gấp 20 lần sau khi nóng máy. Đoán chỗ chậm bằng cách đọc code càng khó. JDK có sẵn công cụ, không cần cài gì thêm.

## Java Flight Recorder

**JFR** ghi sự kiện ngay bên trong JVM: lấy mẫu stack, cấp phát bộ nhớ, GC, khóa, đọc ghi file. Chi phí thấp nên bật được trên production. Kết quả là file `.jfr`, đọc bằng lệnh `jfr` hoặc JDK Mission Control.

JFR **lấy mẫu**: cứ một khoảng ngắn lại nhìn xem thread đang ở phương thức nào. Phương thức hay có mặt là phương thức tốn CPU.

## Câu hỏi nào, công cụ nấy

| Câu hỏi | Công cụ |
|---|---|
| CPU đốt ở đâu? | JFR, `jfr view hot-methods` |
| Ai cấp phát nhiều? | JFR, `jfr view allocation-by-class` |
| Object nào đang chiếm heap? | `jcmd <pid> GC.class_histogram`, heap dump |
| Chương trình đứng yên, vì sao? | `jcmd <pid> Thread.print` |
| Hai cách viết nhỏ, cái nào nhanh? | JMH |

# Ví dụ

## Ví dụ mẫu (I Do): báo cáo chậm

`SlowReport` tính tổng tiền cho 2000 khách từ 20 000 đơn:

`SlowReport.java`:

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

public class SlowReport {
    record Order(int customer, int total) {}

    static List<Order> orders(int count) {
        List<Order> orders = new ArrayList<>();
        for (int n = 0; n < count; n++) {
            orders.add(new Order(n % 2_000, n % 90));
        }
        return orders;
    }

    static List<Integer> customers(List<Order> orders) {
        List<Integer> found = new ArrayList<>();
        for (Order order : orders) {
            if (!found.contains(order.customer())) {
                found.add(order.customer());
            }
        }
        return found;
    }

    static int totalFor(List<Order> orders, int customer) {
        int total = 0;
        for (Order order : orders) {
            if (order.customer() == customer) {
                total += order.total();
            }
        }
        return total;
    }

    static Map<Integer, Integer> build(List<Order> orders) {
        Map<Integer, Integer> report = new TreeMap<>();
        for (int customer : customers(orders)) {
            report.put(customer, totalFor(orders, customer));
        }
        return report;
    }

    public static void main(String[] args) {
        int rounds = args.length > 0 ? Integer.parseInt(args[0]) : 1;
        List<Order> orders = orders(20_000);
        Map<Integer, Integer> report = Map.of();
        for (int round = 0; round < rounds; round++) {
            report = build(orders);
        }
        System.out.println(report.size() + " customers, customer 7 paid " + report.get(7));
    }
}
```

Hãy đoán trước: `customers` hay `totalFor`?

Ghi lại 100 vòng rồi xem:

```bash
javac SlowReport.java
java -XX:StartFlightRecording=filename=rep.jfr,settings=profile SlowReport 100
jfr view hot-methods rep.jfr
```

```
Method                                                                              Samples Percent
----------------------------------------------------------------------------------- ------- -------
SlowReport.totalFor(List, int)                                                          173  60.70%
java.util.ArrayList.indexOfRange(Object, int, int)                                      109  38.25%
SlowReport.customers(List)                                                                1   0.35%
```

Cách đọc:

1. `totalFor` chiếm 61% số mẫu: 2000 khách × 20 000 đơn là 40 triệu lần xem.
2. `indexOfRange` là bên trong của `ArrayList.contains`. Không ai trong code của bạn gọi tên đó. Phải hỏi **ai gọi nó**: `customers`.
3. Hai chỗ đều đáng sửa. Nếu chỉ sửa `customers`, thời gian còn khoảng 61%.

`jfr view` có từ JDK 21. Gõ `jfr view` không tham số để xem danh sách các góc nhìn.

## Hỏi một tiến trình đang chạy

`jcmd` không cần khởi động lại chương trình. Lấy pid bằng `jcmd` không tham số:

```
$ jcmd <pid> GC.class_histogram | head
 num     #instances         #bytes  class name (module)
-------------------------------------------------------
   1:         20000         480000  SlowReport$Order
   2:          8034         351816  [B (java.base@21.0.13.1)

$ jcmd <pid> Thread.print
"main" #1 [560505] prio=5 os_prio=0 cpu=1733.52ms elapsed=1.74s ... runnable
   java.lang.Thread.State: RUNNABLE
	at java.util.ArrayList.indexOfRange(java.base@21.0.13.1/ArrayList.java:298)
```

`[B` là `byte[]`, thường là nội dung của chuỗi. Ở dòng `main`, `cpu` gần bằng `elapsed`: thread này bận tính, không phải chờ. `jcmd <pid> JFR.start duration=60s filename=x.jfr` bật ghi trên tiến trình đang chạy.

## Đọc bản ghi bằng code

JFR có API, nên có thể biến câu "phương thức nóng nhất là gì" thành một phép kiểm tra tự động:

`ReadRecording.java`:

```java
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import jdk.jfr.Recording;
import jdk.jfr.consumer.RecordedEvent;
import jdk.jfr.consumer.RecordedFrame;
import jdk.jfr.consumer.RecordingFile;

public class ReadRecording {
    static Map<String, Integer> samplesByMethod(Path file) throws Exception {
        Map<String, Integer> samples = new HashMap<>();
        for (RecordedEvent event : RecordingFile.readAllEvents(file)) {
            if (event.getEventType().getName().equals("jdk.ExecutionSample") && event.getStackTrace() != null) {
                RecordedFrame top = event.getStackTrace().getFrames().getFirst();
                samples.merge(top.getMethod().getName(), 1, Integer::sum);
            }
        }
        return samples;
    }

    public static void main(String[] args) throws Exception {
        Path file = Files.createTempFile("report", ".jfr");
        try (Recording recording = new Recording()) {
            recording.enable("jdk.ExecutionSample").withPeriod(java.time.Duration.ofMillis(10));
            recording.start();
            SlowReport.main(new String[] {"20"});
            recording.stop();
            recording.dump(file);
        }
        Map<String, Integer> samples = samplesByMethod(file);
        Files.delete(file);
        String hottest = samples.entrySet().stream().max(Map.Entry.comparingByValue()).orElseThrow().getKey();
        System.out.println("enough samples: " + (samples.values().stream().mapToInt(n -> n).sum() > 20));
        System.out.println("hottest method: " + hottest);
    }
}
```

```
2000 customers, customer 7 paid 430
enough samples: true
hottest method: totalFor
```

## Cùng làm (We Do): chọn công cụ

```
1. CPU 100%, không biết vì sao:                            ____
2. CPU 2%, mọi yêu cầu mất 10 giây:                        ____
3. Bộ nhớ sau GC tăng 50 MB mỗi giờ:                       ____
4. `String.format` hay `StringBuilder` cho một dòng CSV:   ____
```

Đáp án: (1) JFR `hot-methods`. (2) `Thread.print` vài lần cách nhau vài giây, xem các thread cùng đứng ở đâu; thường là chờ cơ sở dữ liệu hoặc một khóa. (3) Hai `GC.class_histogram` cách nhau một giờ, so class nào tăng, rồi heap dump để biết ai giữ. (4) JMH.

## Tự làm (You Do)

1. Sửa `SlowReport` để chỉ duyệt đơn một lần. Ghi JFR lại. Phương thức nào đứng đầu bây giờ?
2. Bật `-XX:+HeapDumpOnOutOfMemoryError` cho `CacheLeak` ở bài 053. Mở file `.hprof` bằng một công cụ xem heap và tìm đường từ gốc tới các `byte[]`.
3. Viết một chương trình có hai thread chờ khóa của nhau. `Thread.print` nói gì ở cuối?

Bài 3: JVM tự phát hiện và in `Found one Java-level deadlock`, kèm tên hai thread.

# Lỗi hay gặp

## 1. Đo một lần bằng `nanoTime`

`NaiveTiming.java`:

```java
public class NaiveTiming {
    static double slowSqrtSum(int count) {
        double sum = 0;
        for (int n = 1; n <= count; n++) {
            sum += Math.sqrt(n);
        }
        return sum;
    }

    static long nanos(int count) {
        long start = System.nanoTime();
        double result = slowSqrtSum(count);
        long elapsed = System.nanoTime() - start;
        if (result < 0) {
            throw new AssertionError();
        }
        return elapsed;
    }

    public static void main(String[] args) {
        long first = nanos(1_000);
        long best = Long.MAX_VALUE;
        for (int round = 0; round < 20_000; round++) {
            best = Math.min(best, nanos(1_000));
        }
        System.out.println("the first call is slower than the best call: " + (first > 2 * best));
    }
}
```

```
the first call is slower than the best call: true
```

Vì sao: lần đầu chạy bằng thông dịch, JIT chưa vào. Ngoài ra JIT có thể xóa cả phép tính nếu kết quả không ai dùng; vì thế ví dụ phải kiểm tra `result`. Sửa: dùng JMH cho đoạn nhỏ. Nó lo việc làm nóng, lặp lại và giữ kết quả.

## 2. Chỉ nhìn phương thức của thư viện

Thấy `ArrayList.indexOfRange` rồi kết luận "ArrayList chậm". Sửa: đi ngược stack tới dòng code của mình.

## 3. Lấy heap dump trên production giữa giờ cao điểm

Tiến trình dừng trong lúc ghi, file to bằng heap, và chứa mọi dữ liệu trong bộ nhớ, gồm mật khẩu và thông tin khách. Sửa: thử `class_histogram` trước; dump thì làm trên bản đã rút khỏi load balancer, và bảo vệ file như dữ liệu mật.

## 4. Profile bản chạy với dữ liệu 10 dòng

Phần khởi động JVM chiếm hết. Sửa: dữ liệu cỡ thật, chạy đủ lâu để có vài trăm mẫu.

# Tóm tắt

- JFR ghi từ bên trong JVM với chi phí thấp; `jfr view` đọc ngay trên dòng lệnh.
- `jcmd` hỏi tiến trình đang chạy mà không phải khởi động lại.
- CPU cao thì xem phương thức nóng; CPU thấp mà chậm thì xem thread đang chờ gì.
- Đi từ phương thức thư viện ngược về code của mình.
- So đoạn nhỏ bằng JMH.

Bài tiếp theo: `056-profiling-case-study`, tối ưu trọn một chương trình và chứng minh kết quả.
