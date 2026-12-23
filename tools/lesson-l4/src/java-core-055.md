title: "Công cụ profile cho JVM: JFR, heap dump, jcmd"
+ https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html
+ https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html
+ https://github.com/openjdk/jmh  # micro-benchmarks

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

@@code SlowReport.java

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

@@code ReadRecording.java

@@out ReadRecording.java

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

@@code NaiveTiming.java

@@out NaiveTiming.java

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
=====QUIZ
# Quiz: Công cụ profile cho JVM

Trả lời mà không mở lại bài.

1. JFR tìm phương thức nóng bằng cách nào? Vì sao chi phí thấp?
2. `hot-methods` cho thấy `HashMap.getNode` chiếm 40%. Bước tiếp theo là gì?
3. Dịch vụ chậm nhưng CPU chỉ 3%. Dùng công cụ nào, tìm gì?
4. Trong thread dump, `cpu=20ms elapsed=60s` nói lên điều gì?
5. `[B` đứng đầu class histogram. Nó là gì và thường đến từ đâu?
6. Đồng nghiệp đo hai cách viết, mỗi cách một lần bằng `nanoTime`, rồi chọn cách nhanh hơn 20%. Nêu hai lý do không tin được.
7. Kể hai rủi ro khi lấy heap dump trên production.
8. Một phương thức chiếm 38% số mẫu. Bỏ hẳn nó thì chương trình nhanh lên bao nhiêu?

<details><summary>Đáp án gợi ý</summary>

1. Lấy mẫu stack của các thread theo chu kỳ, thay vì ghi từng lần gọi.
2. Xem stack để biết code nào của mình gọi nó, và gọi bao nhiêu lần.
3. `jcmd <pid> Thread.print` vài lần: các thread cùng chờ ở đâu (cơ sở dữ liệu, khóa, mạng).
4. Thread hầu như không tính toán, gần như lúc nào cũng chờ.
5. `byte[]`, thường là nội dung của `String` hoặc bộ đệm đọc ghi.
6. Lần đầu chưa được JIT biên dịch; một lần đo có nhiễu; JIT có thể đã xóa phép tính (hai ý bất kỳ).
7. Tiến trình dừng lúc ghi; file chứa dữ liệu nhạy cảm; tốn nhiều đĩa.
8. Còn 62% thời gian, tức nhanh khoảng 1,6 lần.

</details>
