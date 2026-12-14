# Roadmap: Java

- Track: `java`
- Học trước: none
- Nguồn chính:
  - https://www.freecodecamp.org/news/the-java-handbook/
  - https://www.freecodecamp.org/news/learn-java-programming
  - https://www.freecodecamp.org/news/object-oriented-programming-in-java
  - https://www.freecodecamp.org/news/jvm-tutorial-java-virtual-machine-architecture-explained-for-beginners/
  - https://www.freecodecamp.org/news/java-collections-framework-reference-guide/
  - https://www.freecodecamp.org/news/generics-in-java/
  - https://www.freecodecamp.org/news/how-java-hashmaps-work-internal-mechanics-explained/
  - https://www.freecodecamp.org/news/comparable-vs-comparator-explained-in-java/
  - https://www.freecodecamp.org/news/functional-programming-in-java
  - https://www.freecodecamp.org/news/introduction-to-solid-principles/
  - https://www.freecodecamp.org/news/object-oriented-design-patterns-with-java/
  - https://www.freecodecamp.org/news/choose-the-right-build-tool-for-your-java-projects
  - https://www.freecodecamp.org/news/how-to-get-started-with-maven-36851d8cfd96
  - https://www.freecodecamp.org/news/java-unit-testing
  - https://www.freecodecamp.org/news/what-are-dtos-java/
  - https://www.freecodecamp.org/news/java-multithreading-producer-consumer-problem/
  - https://docs.spring.io/spring-boot/
  - https://spring.io/guides
  - https://docs.spring.io/spring-framework/reference/core/beans.html
  - https://spring.io/guides/gs/validating-form-input/
  - https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html
  - https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html
  - https://spring.io/projects/spring-data-jpa
  - https://hibernate.org/orm/documentation/
  - https://docs.spring.io/spring-framework/reference/data-access/transaction.html
  - https://docs.spring.io/spring-boot/reference/testing/index.html
  - https://spring.io/projects/spring-amqp
  - https://docs.spring.io/spring-kafka/reference/

Track `database` và `queue` là track chung; bài Spring dùng lại kiến thức ở đó.

## L0 — Beginner
Mục tiêu bậc: đọc và chạy được chương trình Java đơn giản.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 000 | `what-is-java` — Java là gì | Giải thích Java, JVM, triết lý, lịch sử, ưu và nhược điểm | — | https://www.oracle.com/java/technologies/language-environment.html |
| 001 | `jdk-setup` — Cài JDK và IDE | Cài JDK, mở IntelliJ và tạo project Java đầu tiên | — | https://www.freecodecamp.org/news/the-java-handbook/ |
| 002 | `hello-world` — Chương trình đầu tiên | Viết, biên dịch bằng `javac` và chạy bằng `java` | 001 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 003 | `variables-and-types` — Biến và kiểu dữ liệu | Khai báo biến, phân biệt kiểu nguyên thủy và `final` | 002 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 004 | `operators` — Toán tử | Dùng toán tử số học, gán, so sánh và logic | 003 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 005 | `strings` — Xử lý chuỗi | Nối, cắt, so sánh và định dạng chuỗi | 003 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 006 | `conditionals` — Rẽ nhánh | Viết `if/else` và `switch-case` đúng ngữ cảnh | 004, 005 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 007 | `loops` — Vòng lặp | Dùng `for`, `for-each`, `while`, `do-while` | 006 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 008 | `arrays` — Mảng | Khai báo, duyệt, sắp xếp và sao chép mảng | 007 | https://www.freecodecamp.org/news/the-java-handbook/ |

## L1 — Junior
Mục tiêu bậc: xây được tính năng nhỏ với hướng dẫn.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 009 | `methods` — Phương thức | Tách logic thành hàm có tham số và giá trị trả về | 008 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 010 | `classes-and-objects` — Lớp và đối tượng | Tạo lớp, đối tượng và gọi phương thức trên đối tượng | 009 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 011 | `constructors` — Hàm khởi tạo | Viết constructor và nạp chồng constructor | 010 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 012 | `encapsulation` — Đóng gói | Dùng access modifier, getter/setter để giữ bất biến | 011 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 013 | `inheritance` — Kế thừa | Tạo lớp con, gọi `super` và tái dùng hành vi | 012 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 014 | `polymorphism` — Đa hình | Ghi đè phương thức và chọn hành vi lúc chạy | 013 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 015 | `arraylist` — ArrayList | Thêm, xoá, sắp xếp và duyệt `ArrayList` | 008, 014 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 016 | `hashmap` — HashMap | Lưu cặp key-value và chọn key đúng | 015 | https://www.freecodecamp.org/news/the-java-handbook/ |
| 017 | `exceptions` — Ngoại lệ | Bắt và ném ngoại lệ, phân biệt checked và unchecked | 014 | (chưa xác minh) |

## L2 — Mid
Mục tiêu bậc: tự xây và test được một tính năng.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 018 | `collections-framework` — Collections Framework | Chọn `List`, `Set`, `Queue`, `Map` theo nhu cầu | 015, 016 | https://www.freecodecamp.org/news/java-collections-framework-reference-guide/ |
| 019 | `generics` — Generics | Viết lớp và phương thức generic an toàn kiểu | 018 | https://www.freecodecamp.org/news/generics-in-java/ |
| 020 | `comparable-and-comparator` — Sắp xếp đối tượng | Chọn `Comparable` hay `Comparator` cho từng tình huống | 018 | https://www.freecodecamp.org/news/comparable-vs-comparator-explained-in-java/ |
| 021 | `lambdas` — Biểu thức lambda | Viết lambda cho functional interface có sẵn | 019 | https://www.freecodecamp.org/news/functional-programming-in-java |
| 022 | `streams` — Stream API | Lọc, biến đổi và gom dữ liệu bằng pipeline | 021 | https://www.freecodecamp.org/news/functional-programming-in-java |
| 023 | `records` — Record | Thay lớp dữ liệu bằng `record` bất biến | 012, 019 | (chưa xác minh) |
| 024 | `build-tools` — Maven và Gradle | Khai báo dependency, chạy build và test bằng hai build tool | 017 | https://www.freecodecamp.org/news/how-to-get-started-with-maven-36851d8cfd96 |
| 025 | `junit` — Unit test với JUnit | Viết test cho hàm và lớp, mock phụ thuộc bằng Mockito | 024 | https://www.freecodecamp.org/news/java-unit-testing |
| 026 | `spring-boot-project` — Project Spring Boot | Tạo project Spring Boot, chạy app và đọc cấu trúc | 017, 024 | https://docs.spring.io/spring-boot/ |
| 027 | `spring-di` — Dependency injection | Khai báo bean, inject qua constructor và cấu hình | 026 | https://docs.spring.io/spring-framework/reference/core/beans.html |

## L3 — Senior
Mục tiêu bậc: thiết kế được một hệ thống và review người khác.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 028 | `solid-principles` — Nguyên lý SOLID | Nhận diện và sửa vi phạm SOLID trong code thật | 014, 019 | https://www.freecodecamp.org/news/introduction-to-solid-principles/ |
| 029 | `design-patterns` — Design pattern | Áp dụng Strategy, Factory, Observer đúng chỗ | 028 | https://www.freecodecamp.org/news/object-oriented-design-patterns-with-java/ |
| 030 | `layering-and-dto` — Phân lớp và DTO | Tách DTO khỏi entity và map dữ liệu rõ ràng | 029 | https://www.freecodecamp.org/news/what-are-dtos-java/ |
| 031 | `spring-rest` — REST controller | Viết endpoint, đọc path/query param và validate input | 027 | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller.html |
| 032 | `spring-error-handling` — Xử lý lỗi API | Trả lỗi nhất quán bằng `@ControllerAdvice` và `ProblemDetail` | 031 | https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html |
| 033 | `spring-data-jpa` — Truy cập DB với JPA | Map entity, viết repository và kết nối cơ sở dữ liệu | 027, database/013 | https://spring.io/projects/spring-data-jpa |
| 034 | `hibernate-mapping` — Quan hệ entity | Map quan hệ, chọn lazy/eager và nhận diện N+1 | 033 | https://hibernate.org/orm/documentation/ |
| 035 | `transactions` — Transaction | Đặt ranh giới `@Transactional` và kiểm tra rollback | 034, database/016 | https://docs.spring.io/spring-framework/reference/data-access/transaction.html |
| 036 | `spring-testing` — Test ứng dụng Spring | Test slice với MockMvc và test repository trên DB thật | 032, 025 | https://docs.spring.io/spring-boot/reference/testing/index.html |
| 037 | `spring-queue` — Kết nối message queue | Gửi và nhận message bằng Spring AMQP hoặc Spring Kafka | 035, queue/002 | https://spring.io/projects/spring-amqp |

## L4 — Master
Mục tiêu bậc: giải thích được trade-off, internals và dạy lại được.

| # | Bài | Mục tiêu | Học trước | Nguồn |
|---|---|---|---|---|
| 038 | `jvm-architecture` — Kiến trúc JVM | Giải thích class loader, vùng nhớ và chu trình thực thi | 002 | https://www.freecodecamp.org/news/jvm-tutorial-java-virtual-machine-architecture-explained-for-beginners/ |
| 039 | `garbage-collection` — Quản lý bộ nhớ | Giải thích GC và nhận diện rò rỉ bộ nhớ điển hình | 038 | (ngoài freeCodeCamp) |
| 040 | `hashmap-internals` — Bên trong HashMap | Giải thích hash, bucket, resize và độ phức tạp | 016, 038 | https://www.freecodecamp.org/news/how-java-hashmaps-work-internal-mechanics-explained/ |
| 041 | `concurrency` — Lập trình đa luồng | Dùng `synchronized`, `wait/notify`, `BlockingQueue` | 021 | https://www.freecodecamp.org/news/java-multithreading-producer-consumer-problem/ |
| 042 | `performance-profiling` — Đo và tối ưu hiệu năng | Đo bằng công cụ, tìm điểm nóng và chứng minh cải thiện | 039 | (ngoài freeCodeCamp) |
| 043 | `hibernate-tuning` — Tinh chỉnh Hibernate | Dùng fetch join, batch size và cache có đo lường | 034, 042 | https://hibernate.org/orm/documentation/ |
| 044 | `testing-strategy` — Chiến lược kiểm thử | Chọn mức unit, integration, contract cho hệ thống lớn | 036 | https://www.freecodecamp.org/news/object-oriented-programming-in-java |
| 045 | `security-basics` — Bảo mật ứng dụng | Hiểu xác thực, phân quyền và các lỗi phổ biến | 031 | (ngoài freeCodeCamp) |
| 046 | `architecture-tradeoffs` — Trade-off kiến trúc | So sánh monolith, module hoá và microservice bằng chi phí thật | 030, 036 | (ngoài freeCodeCamp) |
| 047 | `capstone-teaching` — Dạy lại | Dựng ví dụ nhỏ và giải thích một chủ đề cho người mới | 043, 046 | (ngoài freeCodeCamp) |
