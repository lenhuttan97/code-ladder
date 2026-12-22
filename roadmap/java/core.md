# Roadmap: Java core

- Track: `java/core`
- Học trước: none
- Nhóm: `java` (theo spec `docs/specs/2026-12-18-track-split-design.md`; tên đầy đủ `java/core`)
- Nguồn chính:
  - https://www.freecodecamp.org/news/the-java-handbook/
  - https://www.freecodecamp.org/news/java-collections-framework-reference-guide/
  - https://www.freecodecamp.org/news/generics-in-java/
  - https://www.freecodecamp.org/news/comparable-vs-comparator-explained-in-java/
  - https://www.freecodecamp.org/news/functional-programming-in-java
  - https://www.freecodecamp.org/news/how-java-hashmaps-work-internal-mechanics-explained/
  - https://www.freecodecamp.org/news/java-multithreading-producer-consumer-problem/
  - https://www.freecodecamp.org/news/jvm-tutorial-java-virtual-machine-architecture-explained-for-beginners/
  - https://www.oracle.com/java/technologies/language-environment.html
  - https://docs.oracle.com/javase/specs/
  - https://dev.java/learn/
  - Allen Downey, Chris Mayfield, *Think Java*, 2nd ed., 2020 (miễn phí, CC BY-NC-SA 4.0): https://greenteapress.com/wp/think-java-2e/
  - David J. Eck, *Introduction to Programming Using Java*, 9th ed., 2022 (miễn phí, CC BY-NC-SA 4.0): https://math.hws.edu/javanotes/
  - https://github.com/Snailclimb/JavaGuide (UNVERIFIED — cộng đồng, chỉ tham khảo, không chép)
  - https://www.baeldung.com/ (UNVERIFIED — cộng đồng, chỉ tham khảo, không chép)
  - https://github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content (UNVERIFIED — tập hợp chủ đề roadmap.sh, thứ tự tệp là alphabet, thứ tự hiển thị web chưa xác minh)

Track `database` và `queue` là track chung; bài core dùng lại kiến thức ở đó khi cần (ví dụ transaction, queue). Các bài Spring/Spring Boot nằm ở track `java/spring` và `java/spring-boot`, không nằm ở đây.

Giấy phép nguồn: *Think Java* và *Introduction to Programming Using Java* (CC BY-NC-SA 4.0) cấm dùng thương mại. Kênh sẽ bật kiếm tiền, nên chỉ đọc để kiểm chứng; giải thích, ví dụ và hình phải tự làm, không diễn giải theo sách.

Phiên bản: code chạy trên Java 21 (LTS). Java 25 là bản LTS mới hơn (https://openjdk.org/projects/jdk/25/); tính năng chỉ có từ Java 25 phải ghi rõ trong bài.

Mỗi khối 3–6 bài kết thúc bằng một mini-project nhỏ chạy được (theo spec §4.3). Bài quá lớn cho video 5–15 phút đã tách (ví dụ `build-tools` → `maven` + `gradle`; `performance-profiling` → `performance-profiling` + `profiling-case-study`).

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình Java đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 000 | `what-is-java` — Java là gì | Giải thích Java, JVM, triết lý, lịch sử, ưu và nhược điểm | — | https://www.oracle.com/java/technologies/language-environment.html |
| 001 | `jdk-setup` — Cài JDK và IDE | Cài JDK, mở IntelliJ và tạo project Java đầu tiên | — | https://www.freecodecamp.org/news/the-java-handbook/ |
| 002 | `hello-world` — Chương trình đầu tiên | Viết, biên dịch bằng `javac` và chạy bằng `java`; biết `main` dạng gọn của Java 25 | 001 | https://www.freecodecamp.org/news/the-java-handbook/; https://openjdk.org/jeps/512 |
| 003 | `variables-and-types` — Biến và kiểu dữ liệu | Khai báo biến, phân biệt kiểu nguyên thủy và `final` | 002 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 004 | `mini-project-java-basics` — Mini-project: chương trình tính toán đơn giản | Dùng JDK, biến, kiểu để xây chương trình tính toán console | 000, 001, 002, 003 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 005 | `operators` — Toán tử | Dùng toán tử số học, gán, so sánh và logic | 004 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 006 | `strings` — Xử lý chuỗi | Nối, cắt, so sánh và định dạng chuỗi | 005 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 007 | `conditionals` — Rẽ nhánh | Viết `if/else` và `switch-case` đúng ngữ cảnh | 006 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 008 | `loops` — Vòng lặp | Dùng `for`, `for-each`, `while`, `do-while` | 007 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 009 | `arrays` — Mảng | Khai báo, duyệt, sắp xếp và sao chép mảng | 008 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 010 | `mini-project-calculator` — Mini-project: máy tính console | Đọc bàn phím bằng `Scanner`; dùng toán tử, chuỗi, rẽ nhánh, vòng lặp, mảng để xây máy tính | 005, 006, 007, 008, 009 | https://www.freecodecamp.org/news/the-java-handbook/ |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 011 | `methods` — Phương thức | Tách logic thành hàm có tham số và giá trị trả về | 010 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 012 | `classes-and-objects` — Lớp và đối tượng | Tạo lớp, đối tượng và gọi phương thức trên đối tượng | 011 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 013 | `constructors` — Hàm khởi tạo | Viết constructor và nạp chồng constructor | 012 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 014 | `encapsulation` — Đóng gói | Dùng access modifier, getter/setter để giữ bất biến | 013 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 015 | `mini-project-bank-account` — Mini-project: tài khoản ngân hàng | Dùng lớp, đối tượng, đóng gói để xây tài khoản ngân hàng | 012, 013, 014 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 016 | `inheritance` — Kế thừa | Tạo lớp con, gọi `super` và tái dùng hành vi | 015 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 017 | `polymorphism` — Đa hình | Ghi đè phương thức và chọn hành vi lúc chạy | 016 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 018 | `arraylist` — ArrayList | Thêm, xoá, sắp xếp và duyệt `ArrayList` | 009, 017 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 019 | `hashmap` — HashMap | Lưu cặp key-value và chọn key đúng | 018 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 020 | `mini-project-library-catalog` — Mini-project: catalog sách | Dùng lớp, kế thừa, `ArrayList` và `HashMap` để xây catalog sách | 016, 017, 018, 019 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 021 | `interfaces-and-abstract-classes` — Interface và abstract class | Viết code dựa vào interface; chọn giữa interface và abstract class; đọc được `default` method | 017, 018 | https://dev.java/learn/interfaces/; https://dev.java/learn/inheritance/abstract-classes/ |
| 022 | `enums` — Enum | Thay hằng số rời rạc bằng `enum` có trường và phương thức; dùng với `switch` | 007, 012 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Enum.html |
| 023 | `exceptions` — Ngoại lệ | Bắt và ném ngoại lệ, phân biệt checked và unchecked; đọc stack trace và đặt breakpoint để tìm lỗi | 017 | https://www.freecodecamp.org/news/the-java-handbook/ (UNVERIFIED); https://dev.java/learn/debugging/ |
| 024 | `mini-project-payment` — Mini-project: thanh toán nhiều cách | Một interface thanh toán có nhiều cách trả, trạng thái bằng enum, lỗi báo bằng ngoại lệ | 021, 022, 023 | https://dev.java/learn/interfaces/ |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 025 | `collections-framework` — Collections Framework | Chọn `List`, `Set`, `Queue`, `Map` theo nhu cầu | 018, 019 | https://www.freecodecamp.org/news/java-collections-framework-reference-guide/ |
| 026 | `generics` — Generics | Viết lớp và phương thức generic an toàn kiểu | 025 | https://www.freecodecamp.org/news/generics-in-java/ |
| 027 | `comparable-and-comparator` — Sắp xếp đối tượng | Chọn `Comparable` hay `Comparator` cho từng tình huống | 025 | https://www.freecodecamp.org/news/comparable-vs-comparator-explained-in-java/ |
| 028 | `lambdas` — Biểu thức lambda | Viết lambda cho functional interface có sẵn | 026 | https://www.freecodecamp.org/news/functional-programming-in-java |
| 029 | `streams` — Stream API và Optional | Lọc, biến đổi và gom dữ liệu bằng pipeline; dùng `Optional` cho kết quả có thể vắng mặt | 028 | https://www.freecodecamp.org/news/functional-programming-in-java; https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Optional.html |
| 030 | `records` — Record | Thay lớp dữ liệu bằng `record` bất biến | 012, 026 | https://www.freecodecamp.org/news/the-java-handbook/ (UNVERIFIED) |
| 031 | `mini-project-data-processor` — Mini-project: bộ xử lý dữ liệu | Dùng Collections, Generics, Lambda, Stream để xử lý dữ liệu | 025, 026, 027, 028, 029, 030 | https://www.freecodecamp.org/news/functional-programming-in-java |
| 032 | `maven` — Maven (công cụ build) | Khai báo dependency, chạy build và test bằng Maven | 023 | https://www.freecodecamp.org/news/how-to-get-started-with-maven-36851d8cfd96 |
| 033 | `gradle` — Gradle (công cụ build) | Khai báo dependency, chạy build và test bằng Gradle | 023 | https://www.baeldung.com/gradle (UNVERIFIED) |
| 034 | `sealed-and-pattern-matching` — Sealed class và pattern matching | Giới hạn lớp con bằng `sealed`; xử lý từng trường hợp bằng `switch` pattern và record pattern | 021, 030 | https://openjdk.org/jeps/409; https://openjdk.org/jeps/441 |
| 035 | `junit` — Unit test với JUnit | Viết test cho hàm và lớp, mock phụ thuộc bằng Mockito | 032 | https://www.freecodecamp.org/news/java-unit-testing |
| 036 | `file-io` — Xử lý tệp (File I/O) | Đọc/ghi tệp bằng `java.nio.file.Files`, `InputStream`/`OutputStream` | 023 | https://docs.oracle.com/javase/tutorial/essential/io/ (UNVERIFIED) |
| 037 | `mini-project-task-manager-file` — Mini-project: task manager lưu tệp | Dùng Maven/Gradle, JUnit test, File I/O để xây ứng dụng quản lý tác vụ lưu dữ liệu ra tệp | 025, 026, 035, 036 | https://www.freecodecamp.org/news/java-unit-testing |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 038 | `solid-principles` — Nguyên lý SOLID | Nhận diện và sửa vi phạm SOLID trong code thật | 014, 026, 021 | https://www.freecodecamp.org/news/introduction-to-solid-principles/ |
| 039 | `design-patterns` — Design pattern | Áp dụng Strategy, Factory, Observer đúng chỗ | 038 | https://www.freecodecamp.org/news/object-oriented-design-patterns-with-java/ |
| 040 | `layering-and-dto` — Phân lớp và DTO | Tách DTO khỏi entity và map dữ liệu rõ ràng | 039 | https://www.freecodecamp.org/news/what-are-dtos-java/ |
| 041 | `regex` — Biểu thức chính quy | Viết biểu thức chính quy bằng `java.util.regex.Pattern`/`Matcher` | 006 | https://www.baeldung.com/java-regex (UNVERIFIED) |
| 042 | `java-time` — Ngày tháng (`java.time`) | Dùng `LocalDate`, `LocalDateTime`, `ZonedDateTime`, `DateTimeFormatter` | 003 | https://docs.oracle.com/javase/8/docs/api/java/time/LocalDate.html (UNVERIFIED) |
| 043 | `logging` — Ghi log (SLF4J/Logback/Log4j2) | Cấu hình log theo mức, không log dữ liệu nhạy cảm | 037 | https://www.baeldung.com/logging (UNVERIFIED) |
| 044 | `mini-project-invoice-generator` — Mini-project: máy xuất hóa đơn | Dùng SOLID, patterns, DTO, regex, java-time, logging để xây hóa đơn | 038, 039, 040, 041, 042, 043 | https://www.freecodecamp.org/news/object-oriented-programming-in-java |
| 045 | `javadoc` — Javadoc / tài liệu mã | Viết Javadoc cho lớp và phương thức, tạo tài liệu HTML | 012 | https://docs.oracle.com/en/java/javase/21/javadoc/javadoc-tool.html |
| 046 | `concurrency` — Lập trình đa luồng (cơ bản) | Tạo `Thread`, nhận ra race condition, dùng `synchronized` và `BlockingQueue` | 020, 023 | https://www.freecodecamp.org/news/java-multithreading-producer-consumer-problem/ |
| 047 | `executors-and-futures` — ExecutorService và CompletableFuture | Chạy tác vụ bằng thread pool, nối tác vụ bất đồng bộ, xử lý lỗi và timeout | 028, 046 | https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/CompletableFuture.html |
| 048 | `virtual-threads` — Virtual thread | Dùng virtual thread (Java 21+) cho việc chờ I/O; biết khi nào không giúp được | 047 | https://openjdk.org/jeps/444; https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html |
| 049 | `networking` — Mạng (socket) | Mở kết nối TCP bằng `java.net.Socket`/`ServerSocket`, gửi/nhận dữ liệu | 036 | https://docs.oracle.com/javase/tutorial/networking/ (UNVERIFIED) |
| 050 | `modules` — Java modules (JPMS) | Khai báo `module-info.java`, xuất/hạn chế gói, chạy module | 032 | https://dev.java/learn/modules/ |
| 051 | `mini-project-network-chat` — Mini-project: trò chuyện mạng đơn giản | Dùng Socket, thread pool hoặc virtual thread, File I/O để xây ứng dụng nhắn tin client-server | 046, 047, 048, 049, 050 | https://docs.oracle.com/javase/tutorial/networking/ (UNVERIFIED) |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 052 | `jvm-architecture` — Kiến trúc JVM | Giải thích class loader, vùng nhớ và chu kỳ thực thi | 002 | https://www.freecodecamp.org/news/jvm-tutorial-java-virtual-machine-architecture-explained-for-beginners/ |
| 053 | `garbage-collection` — Quản lý bộ nhớ (GC) | Giải thích GC và nhận diện rò rỉ bộ nhớ điển hình | 052 | https://www.freecodecamp.org/news/the-java-handbook/ (UNVERIFIED — ngoài freeCodeCamp) |
| 054 | `hashmap-internals` — Bên trong HashMap | Giải thích hash, bucket, resize và độ phức tạp | 019, 052 | https://www.freecodecamp.org/news/how-java-hashmaps-work-internal-mechanics-explained/ |
| 055 | `performance-profiling` — Công cụ profilers (internals) | Dùng JDK Flight Recorder, heap dump, công cụ theo dõi hiệu năng | 052, 053 | https://docs.oracle.com/en/java/javase/21/troubleshoot/diagnostic-tools.html; https://docs.oracle.com/en/java/javase/21/jfapi/ |
| 056 | `profiling-case-study` — Tìm điểm nóng và chứng minh cải thiện | Chụp profile, tìm điểm nóng, tối ưu và chứng minh cải thiện bằng số liệu thật | 055 | https://www.baeldung.com/java-profiling (UNVERIFIED) |
| 057 | `mini-project-performance-report` — Mini-project: báo cáo tối ưu hiệu năng | Chụp profile, tìm điểm nóng, tối ưu và trình bày báo cáo | 052, 053, 055, 056 | https://www.baeldung.com/java-profiling (UNVERIFIED) |
| 058 | `testing-strategy` — Chiến lược kiểm thử | Chọn mức unit, integration, contract cho hệ thống lớn | 035 | https://www.freecodecamp.org/news/object-oriented-programming-in-java |
| 059 | `security-basics` — Bảo mật ứng dụng | Hiểu xác thực, phân quyền và các lỗi phổ biến | 040 | https://www.baeldung.com/spring-security (UNVERIFIED — ngoài freeCodeCamp) |
| 060 | `architecture-tradeoffs` — Trade-off kiến trúc | So sánh monolith, module hoá và microservice bằng chi phí thật | 040, 058 | https://github.com/Snailclimb/JavaGuide (UNVERIFIED) |
| 061 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 053, 060 | https://dev.java/learn/ (UNVERIFIED — ngoài freeCodeCamp) |

## Đối chiếu từ roadmap/java.md

| roadmap/java.md (old#) | Bài | → java/core# | Ghi chú |
|---|---|---|---|
| 000 | what-is-java | 000 | Giữ nguyên |
| 001 | jdk-setup | 001 | Giữ nguyên |
| 002 | hello-world | 002 | Giữ nguyên |
| 003 | variables-and-types | 003 | Giữ nguyên |
| 004 | operators | 005 | Đổi số |
| 005 | strings | 006 | Đổi số |
| 006 | conditionals | 007 | Đổi số |
| 007 | loops | 008 | Đổi số |
| 008 | arrays | 009 | Đổi số |
| 009 | methods | 011 | Đổi số |
| 010 | classes-and-objects | 012 | Đổi số |
| 011 | constructors | 013 | Đổi số |
| 012 | encapsulation | 014 | Đổi số |
| 013 | inheritance | 016 | Đổi số |
| 014 | polymorphism | 017 | Đổi số |
| 015 | arraylist | 018 | Đổi số |
| 016 | hashmap | 019 | Đổi số |
| 017 | exceptions | 023 | Đổi số |
| 018 | collections-framework | 025 | Đổi số |
| 019 | generics | 026 | Đổi số |
| 020 | comparable-and-comparator | 027 | Đổi số |
| 021 | lambdas | 028 | Đổi số |
| 022 | streams | 029 | Đổi số |
| 023 | records | 030 | Đổi số |
| 024 | build-tools | 032 + 033 | Tách thành `maven` và `gradle` |
| 025 | junit | 035 | Đổi số |
| 026 | spring-boot-project | (rời track) | Đi sang `java/spring-boot` |
| 027 | spring-di | (rời track) | Đi sang `java/spring` |
| 028 | solid-principles | 038 | Đổi số |
| 029 | design-patterns | 039 | Đổi số |
| 030 | layering-and-dto | 040 | Đổi số |
| 031 | spring-rest | (rời track) | Đi sang `java/spring-boot` |
| 032 | spring-error-handling | (rời track) | Đi sang `java/spring-boot` |
| 033 | spring-data-jpa | (rời track) | Đi sang `java/spring-boot` |
| 034 | hibernate-mapping | (rời track) | Đi sang `java/spring-boot` |
| 035 | transactions | (rời track) | Thuộc `database/core#019` (khái niệm transaction) |
| 036 | spring-testing | (rời track) | Đi sang `java/spring-boot` |
| 037 | spring-queue | (rời track) | Đi sang `java/spring-boot` / `queue/core` |
| 038 | jvm-architecture | 052 | Đổi số |
| 039 | garbage-collection | 053 | Đổi số |
| 040 | hashmap-internals | 054 | Đổi số |
| 041 | concurrency | 046 | Đổi số |
| 042 | performance-profiling | 055 + 056 | Tách thành `performance-profiling` + `profiling-case-study` |
| 043 | hibernate-tuning | (rời track) | Đi sang `java/spring-boot` |
| 044 | testing-strategy | 058 | Đổi số |
| 045 | security-basics | 059 | Đổi số |
| 046 | architecture-tradeoffs | 060 | Đổi số |
| 047 | capstone-teaching | 061 | Đổi số |

Bài mới (không có trong roadmap/java.md): `mini-project-java-basics` (004), `mini-project-calculator` (010), `mini-project-bank-account` (015), `mini-project-library-catalog` (020), `mini-project-data-processor` (031), `mini-project-task-manager-file` (037), `mini-project-invoice-generator` (044), `mini-project-network-chat` (051), `mini-project-performance-report` (057), `file-io` (036), `regex` (041), `java-time` (042), `logging` (043), `javadoc` (045), `networking` (049), `modules` (050), `profiling-case-study` (056). Thêm 2026-12-22: `sealed-and-pattern-matching` (034), `executors-and-futures` (047), `virtual-threads` (048); `concurrency` chuyển từ L4 xuống L3 (046) để học trước bài mạng. Nguồn: mục 4.1 của `docs/specs/2026-12-18-youtube-curriculum-research.md` và roadmap.sh/java (`github.com/nilbuild/developer-roadmap/tree/master/roadmaps/java/content`).

Cập nhật 2026-12-22 (rà cho người mới): thêm `interfaces-and-abstract-classes` (021), `enums` (022), `mini-project-payment` (024); `mini-project-library-catalog` lên trước ngoại lệ (020); nhập bàn phím nằm trong bài 010, gỡ lỗi nằm trong bài 023.
