---
title: "Java là gì? Sinh ra để giải bài toán nào, và giải bằng cách nào"
track: java
level: L0
prereqs: []
status: scripted
scene3d: null
sources:
  - https://www.oracle.com/java/technologies/language-environment.html
  - https://www.cs.columbia.edu/~sedwards/papers/sun1995java.pdf
  - https://www.baeldung.com/java-history
  - https://www.ebsco.com/research-starters/computer-science/sun-microsystems-introduces-java
  - https://www.infoq.com/news/2006/11/open-source-java
  - https://www.sec.gov/Archives/edgar/data/1341439/000119312510015241/dex991.htm
  - https://openjdk.org/jeps/322
  - https://openjdk.org/jeps/330
  - https://openjdk.org/jeps/458
  - https://openjdk.org/jeps/444
  - https://openjdk.org/jeps/512
  - https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-2.html
  - https://docs.oracle.com/javase/specs/jvms/se25/html/jvms-5.html
  - https://www.cs.cornell.edu/courses/cs2112/2025fa/recitations/14jvm/JVM.pdf
  - https://www.oracle.com/java/technologies/java-se-support-roadmap.html
  - https://www.oracle.com/news/announcement/oracle-releases-java-27-and-strengthens-post-quantum-cryptography-support-2026-09-15/
  - https://www.infoq.com/news/2026/09/java27-released/
  - https://dev.java/learn/
  - https://www.infoq.com/news/2023/10/java-at-netflix-bakker/
  - https://developer.android.com/guide/components/fundamentals
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học:

- Nói được Java là gì bằng một câu, và phân biệt ngôn ngữ Java với JVM.
- **Kể được bài toán Java sinh ra để giải, triết lý rút ra từ bài toán đó, và
  cơ chế cụ thể Java dùng để thực hiện từng triết lý.**
- Mô tả được đường đi của một chương trình Java: từ file `.java` qua `javac`,
  bytecode, JVM, trình thông dịch và JIT.
- Nắm các mốc lớn trong lịch sử Java, từ 1991 đến Java 27 (2026).
- Giải thích được vì sao hệ thống lớn chọn Java, và nhìn nhược điểm của Java
  như cái giá phải trả cho triết lý của nó.

# Giải thích

## 1. Java là gì?

**Java là một ngôn ngữ lập trình, đi kèm một máy ảo (JVM) để chạy chương trình
viết bằng nó.**

Giống như là: bạn viết một cuốn sách bằng tiếng Việt và muốn người Nhật, người Pháp,
người Đức đều đọc được.

- Cách cũ (C, C++): dịch riêng cuốn sách sang từng thứ tiếng. Mỗi loại máy
  (Windows, macOS, Linux, chip Intel, chip ARM) là một thứ tiếng. Muốn chạy ở
  máy nào thì phải dịch lại cho máy đó.
- Cách của Java: dịch cuốn sách **một lần** sang một "ngôn ngữ chung" gọi là
  **bytecode**. Nước nào cũng có sẵn một **phiên dịch viên** là **JVM** (Java
  Virtual Machine, máy ảo Java). Phiên dịch viên đọc bytecode rồi nói lại bằng
  tiếng của máy đó.

| Tên | Là gì | Ví dụ |
|---|---|---|
| JVM | máy ảo chạy bytecode | phiên dịch viên |
| JRE | JVM + thư viện chuẩn, đủ để **chạy** | phiên dịch viên + bộ từ điển |
| JDK | JRE + công cụ (`javac`, `javap`, `jshell`, …), đủ để **viết và dịch** | cả xưởng in sách |

## 2. Triết lý: Java sinh ra để giải bài toán gì, và giải thế nào

Muốn hiểu một ngôn ngữ, hãy hỏi ba câu: **nó sinh ra để giải bài toán nào? Từ
bài toán đó rút ra triết lý gì? Và nó dùng cơ chế gì để thực hiện triết lý
ấy?** Mọi ưu điểm và nhược điểm của Java đều lần ngược được về ba câu này.

### Bối cảnh: bài toán năm 1991

Năm 1991, tại Sun Microsystems, nhóm của James Gosling bắt đầu **Green
Project**: viết phần mềm cho thiết bị điện tử tiêu dùng như TV, hộp giải mã.
Họ dùng C++ và gặp năm vấn đề:

1. **Thiết bị dùng đủ loại chip.** Mỗi lần đổi chip phải dịch lại, thậm chí
   sửa lại code.
2. **Lỗi bộ nhớ của C/C++ làm treo máy.** Con trỏ trỏ sai chỗ, quên giải phóng
   bộ nhớ, ghi tràn mảng. Máy tính treo thì khởi động lại được; TV của khách
   hàng treo thì là sản phẩm lỗi.
3. **Code đi qua mạng.** Thiết bị nối mạng sẽ nhận code từ nơi khác. Code đó
   có thể chứa lỗi, hoặc cố tình phá hoại.
4. **C++ quá phức tạp.** Nhiều tính năng, nhiều cách tự bắn vào chân mình.
5. **Thiết bị phải làm nhiều việc cùng lúc.** Vừa nhận tín hiệu, vừa vẽ giao
   diện, vừa xử lý bấm nút.

Thị trường thiết bị thông minh khi đó chưa sẵn sàng. Nhưng năm 1993–1995
**Internet bùng nổ**, và Internet có **đúng năm vấn đề đó**: hàng triệu máy
khác loại, code tải về từ trang web lạ, cần an toàn và chạy được ở mọi nơi.
Java đến đúng lúc.

### Từ bài toán đến triết lý, từ triết lý đến cơ chế

Sách trắng *The Java Language Environment* (Gosling và McGilton, 1996) nêu năm
mục tiêu thiết kế. Bảng dưới nối mỗi mục tiêu với vấn đề nó giải và cơ chế cụ
thể trong Java:

| Vấn đề | Triết lý | Java thực hiện bằng cơ chế gì |
|---|---|---|
| Đủ loại chip, đủ loại hệ điều hành | **Trung lập kiến trúc, di động**: "Write once, run anywhere" | Dịch ra **bytecode** thay vì mã máy; **JVM** cho từng nền tảng; kích thước kiểu dữ liệu cố định (`int` luôn 32 bit ở mọi máy, khác với C); thư viện chuẩn giống nhau ở mọi nơi |
| Lỗi bộ nhớ làm treo máy | **Vững chắc (robust)** | **Không có phép toán con trỏ**; **bộ dọn rác (garbage collector)** tự giải phóng bộ nhớ; **kiểm tra chỉ số mảng** khi chạy (ghi tràn thì báo lỗi `ArrayIndexOutOfBoundsException`, không âm thầm ghi đè); **kiểu tĩnh** bắt lỗi sai kiểu lúc biên dịch; **ngoại lệ (exception)** buộc xử lý lỗi rõ ràng |
| Code lạ từ mạng | **An toàn (secure)** | **Bytecode verifier** kiểm tra bytecode trước khi chạy (không nhảy lung tung, không giả kiểu dữ liệu); **class loader** tách code tin cậy và code lạ; ban đầu có **sandbox** cho applet |
| C++ quá phức tạp | **Đơn giản, hướng đối tượng, quen thuộc** | Cú pháp giống C/C++ để lập trình viên chuyển sang dễ; **bỏ** đa kế thừa lớp (thay bằng `interface`), nạp chồng toán tử, file header, tự quản lý bộ nhớ; mọi thứ nằm trong lớp (class) |
| Làm nhiều việc cùng lúc | **Đa luồng (threaded)** | Lớp `Thread` và từ khoá `synchronized` có sẵn trong ngôn ngữ, không phải thư viện ngoài; từ Java 21 có **virtual thread** (JEP 444) |
| Thông dịch thì chậm | **Hiệu năng cao** | Trình biên dịch **JIT** dịch đoạn code chạy nhiều thành mã máy ngay lúc chạy (demo bên dưới: nhanh gấp khoảng 9 lần) |
| Hệ thống cần mở rộng khi đang chạy | **Động (dynamic)** | Lớp được **nạp khi cần** (lazy loading), có thể nạp lớp mới lúc chương trình đang chạy |

Một triết lý không có trong sách trắng nhưng quyết định số phận Java về sau:
**tương thích ngược**. Code và file `.class` viết cho Java cũ phần lớn vẫn chạy
trên JVM mới. Java chấp nhận tiến chậm để không làm vỡ code của người dùng.

### Cái giá của triết lý

Không có lựa chọn nào miễn phí. Mỗi cơ chế ở trên đều có giá:

| Cơ chế | Cái giá |
|---|---|
| Bytecode + JVM | phải khởi động JVM trước, nên khởi động chậm hơn chương trình dịch thẳng ra mã máy |
| Garbage collector | tốn thêm RAM; đôi khi khựng ngắn để dọn rác |
| Kiểu tĩnh, mọi thứ trong class | code dài dòng hơn Python, JavaScript |
| Tương thích ngược | tính năng mới ra chậm và thận trọng; nhiều cách làm cũ vẫn tồn tại song song |
| Không có con trỏ, chạy trong máy ảo | không hợp lập trình cấp thấp (driver, nhân hệ điều hành) |

Nhìn theo cách này, nhược điểm của Java không phải là "lỗi thiết kế". Đó là
**đánh đổi có chủ đích**: Java chọn an toàn, ổn định, chạy mọi nơi, và trả giá
bằng tốc độ khởi động, RAM và sự ngắn gọn.

## 3. Java biên dịch và chạy như thế nào

### Hai bước: `javac` rồi `java`

```
Hello.java ──javac──> Hello.class ──java──> JVM ──> chạy trên Windows / macOS / Linux
 (mã nguồn)            (bytecode)
```

1. **Biên dịch (`javac Hello.java`)**: `javac` đọc mã nguồn, kiểm tra cú pháp
   và kiểu dữ liệu. Có lỗi thì dừng ngay, chưa chạy gì cả. Không lỗi thì tạo
   ra `Hello.class` chứa **bytecode**: các lệnh cho JVM, không phải cho chip
   thật. File `.class` nào cũng bắt đầu bằng 4 byte `CA FE BA BE`.
2. **Chạy (`java Hello`)**: lệnh `java` khởi động JVM, JVM nạp `Hello.class`
   và bắt đầu từ hàm `main`.

### Bên trong JVM

Có thể hiểu là: JVM như một nhà máy nhận "bản vẽ" (file `.class`) và sản xuất theo
bản vẽ đó.

1. **Nạp lớp (class loading)**: **class loader** tìm và đọc file `.class` khi
   lớp được dùng lần đầu. Có nhiều class loader xếp tầng (bootstrap cho thư
   viện lõi như `java.lang`, platform, application cho code của bạn). Loader
   con hỏi loader cha trước, nên code của bạn không "giả mạo" được lớp lõi như
   `java.lang.String`.
2. **Liên kết (linking)**, gồm ba bước:
   - **Kiểm tra (verification)**: **bytecode verifier** kiểm tra bytecode có
     hợp lệ và an toàn không. Đây là "bảo vệ cổng" của triết lý an toàn.
   - **Chuẩn bị (preparation)**: cấp bộ nhớ cho biến `static`, gán giá trị mặc
     định.
   - **Phân giải (resolution)**: đổi tên tượng trưng (ví dụ
     `java/lang/System.out`) thành địa chỉ thật.
3. **Khởi tạo (initialization)**: chạy khối khởi tạo `static` của lớp.
4. **Thực thi (execution engine)**:
   - **Trình thông dịch (interpreter)**: đọc và chạy từng lệnh bytecode. Bắt
     đầu ngay, nhưng chậm.
   - **JIT (Just-In-Time compiler)**: JVM đếm xem đoạn code nào chạy nhiều
     ("điểm nóng", nên máy ảo phổ biến nhất tên là **HotSpot**). Đoạn nóng được
     dịch ra mã máy thật. HotSpot dùng **biên dịch phân tầng**: **C1** dịch
     nhanh, tối ưu vừa phải; đoạn nào còn nóng hơn nữa thì **C2** dịch lại, tối
     ưu mạnh tay.
   - **Garbage collector**: tự dọn những đối tượng không còn ai dùng.

Ví dụ về JIT: lần đầu đi đường mới, bạn vừa đi vừa nhìn bản đồ (thông dịch).
Đường nào đi mỗi ngày thì bạn thuộc lòng, đi không cần bản đồ (mã máy đã dịch
sẵn). Vì thế chương trình Java **càng chạy lâu càng nhanh** — rất hợp với
server chạy liên tục hàng tháng.

### Bộ nhớ của JVM khi chạy

| Vùng | Chứa gì | Ví dụ |
|---|---|---|
| Heap | mọi đối tượng (`new ...`); garbage collector dọn ở đây | nhà kho chung |
| Stack (mỗi thread một stack) | biến cục bộ, lời gọi hàm đang chạy | bàn làm việc riêng của từng công nhân |
| Method area | thông tin lớp, bytecode của các hàm, hằng số | tủ hồ sơ bản vẽ |
| PC register (mỗi thread một cái) | đang chạy tới lệnh bytecode nào | ngón tay chỉ dòng đang đọc |

### Các cách chạy ngắn hơn trong Java hiện đại

- **Java 9**: `jshell` — gõ từng dòng Java và thấy kết quả ngay, không cần
  tạo file.
- **Java 11** (JEP 330): `java Hello.java` — chạy thẳng file mã nguồn. JVM tự
  dịch trong bộ nhớ, không tạo file `.class`.
- **Java 22** (JEP 458): cách chạy trên áp dụng được cho chương trình gồm nhiều
  file.
- **Java 25** (JEP 512): chương trình nhỏ không cần khai báo `class` và
  `public static void main(String[] args)`:

  ```java
  void main() {
      IO.println("Xin chao!");
  }
  ```

  Mục đích: người mới học bắt đầu dễ hơn, đúng với triết lý "đơn giản".

## 4. Lịch sử và sự phát triển

### Khởi đầu: không phải cho web (1991–1996)

- **1991**: Green Project ở Sun Microsystems, cho thiết bị điện tử tiêu dùng.
- Ngôn ngữ tên **Oak** (cây sồi ngoài văn phòng), sau đổi thành **Java** (tên
  một loại cà phê) vì trùng nhãn hiệu.
- **1993–1995**: chuyển hướng sang web. Nhóm viết trình duyệt WebRunner, sau
  đổi tên thành **HotJava**, chạy được chương trình Java nhỏ (applet) trong
  trang web.
- **23/01/1996**: **JDK 1.0** chính thức ra mắt.

### Lớn lên: từ applet sang máy chủ (1996–2010)

- Applet dần biến mất (chậm, nhiều lỗ hổng). Java tìm được "nhà" thật sự:
  **máy chủ doanh nghiệp**.
- Các nhánh: Java SE (chuẩn), Java EE (doanh nghiệp, nay là Jakarta EE), Java
  ME (thiết bị nhỏ). Android về sau cũng dùng ngôn ngữ Java để viết app.
- **13/11/2006**: Sun phát hành Java theo giấy phép mã nguồn mở GPL v2, lập dự
  án **OpenJDK**.
- **27/01/2010**: Oracle hoàn tất mua lại Sun (khoảng 7,4 tỷ USD), từ đó quản
  lý Java.

### Hiện đại hoá: nhịp 6 tháng (2014–nay)

- **Java 8 (2014)**: lambda và Stream — viết code ngắn gọn kiểu hàm. Đến nay
  vẫn còn nhiều hệ thống chạy Java 8.
- **Java 10 (03/2018)**: bắt đầu đánh số theo thời gian (JEP 322) — ra bản mới
  **mỗi 6 tháng** (tháng 3 và tháng 9), thay vì chờ nhiều năm một bản lớn.
- **LTS (Long-Term Support, hỗ trợ dài hạn)**: doanh nghiệp thường chỉ dùng các
  bản này: **8, 11, 17, 21, 25**. Oracle dự định 2 năm một bản LTS; bản kế tiếp
  dự kiến là Java 29 (09/2027).
- **Java 21 (09/2023, LTS)**: virtual thread (JEP 444) — chạy hàng triệu tác vụ
  song song nhẹ nhàng, rất hợp với server.
- **Java 25 (09/2025, LTS)**: chương trình nhỏ gọn kiểu `void main()` (JEP
  512).
- **Java 27 (15/09/2026)**: bản mới nhất lúc viết bài (12/2026). G1 thành bộ
  dọn rác mặc định ở mọi nơi; thêm trao đổi khoá lai cho TLS 1.3 để chuẩn bị
  cho mật mã hậu lượng tử. Java 28 dự kiến ra 03/2027.

## 5. Vì sao hệ thống lớn tin dùng Java?

Hệ thống lớn (ngân hàng, bảo hiểm, viễn thông, thương mại điện tử) cần: **chạy
ổn định nhiều năm, chịu tải lớn, nhiều người cùng sửa mà không vỡ.** Đó gần
như chính là triết lý của Java:

1. **Ổn định, tương thích ngược.** Hệ thống ngân hàng sống 10–20 năm. Bản LTS
   được hỗ trợ nhiều năm (Java 21: hỗ trợ mở rộng tới 09/2031).
2. **Kiểu tĩnh bắt lỗi sớm.** Lỗi "đưa chữ vào ô số" bị bắt **trước khi** chạy,
   không phải lúc khách hàng đang chuyển tiền.
3. **JVM càng chạy lâu càng nhanh.** JIT tối ưu đúng những đoạn code nóng của
   server chạy liên tục.
4. **Không có lỗi bộ nhớ kiểu C.** Không con trỏ, có GC, có kiểm tra mảng:
   ít sự cố sập hệ thống, ít lỗ hổng tràn bộ đệm.
5. **Đa luồng có sẵn.** Xử lý hàng nghìn yêu cầu cùng lúc; virtual thread làm
   việc này rẻ hơn.
6. **Hệ sinh thái khổng lồ.** Spring Boot (backend), Hibernate (database),
   Kafka (hàng đợi), Maven/Gradle (build).
7. **Dễ tuyển người, dễ bàn giao.** Code dài dòng nhưng rõ ràng; dự án hàng
   trăm người vẫn đọc được code của nhau.
8. **Công cụ chẩn đoán tốt.** JDK có sẵn công cụ xem bộ nhớ, luồng, hiệu năng
   khi hệ thống đang chạy (ví dụ JDK Flight Recorder).

Trong thực tế:

- **Netflix** dùng Java cho hệ thống backend; kỹ sư Netflix trình bày cách họ
  dùng Java (kiến trúc, kế hoạch lên JDK 21) tại QCon San Francisco 2023.
- **Android**: app Android viết được bằng Kotlin, Java hoặc C++.

## 6. Ưu và nhược điểm

| Ưu điểm | Nhược điểm (cái giá tương ứng) |
|---|---|
| Chạy mọi nơi có JVM | Khởi động chậm hơn Go, Rust; kém hợp hàm serverless chạy vài giây |
| Kiểu tĩnh, bắt lỗi sớm | Code dài dòng hơn Python, JavaScript |
| Bộ nhớ tự dọn, không lỗi con trỏ | Tốn RAM hơn; GC có thể gây khựng ngắn |
| Càng chạy lâu càng nhanh nhờ JIT | Không hợp lập trình hệ thống cấp thấp |
| Tương thích ngược, LTS dài | Nhiều hệ thống "kẹt" ở Java 8 vì ngại nâng cấp |
| Hệ sinh thái, cộng đồng rất lớn | Nhiều framework và cấu hình, người mới dễ choáng |
| Đa luồng mạnh, có virtual thread | Bản quyền Oracle JDK đổi nhiều lần, dễ nhầm; có bản OpenJDK miễn phí (Temurin, Corretto, …) |

Java vẫn đang trả bớt giá: cú pháp ngắn hơn (`var`, `record`, `void main()`),
khởi động nhanh hơn (GraalVM native image, CDS), RAM nhẹ hơn qua từng bản.

**Khi nào chọn Java?** Backend doanh nghiệp, hệ thống giao dịch, xử lý dữ liệu
lớn, dự án nhiều người và sống lâu năm.

**Khi nào cân nhắc thứ khác?** Script nhỏ, phân tích dữ liệu nhanh (Python);
giao diện web (JavaScript/TypeScript); công cụ dòng lệnh khởi động tức thì (Go,
Rust); lập trình cấp thấp (C, Rust).

# Ví dụ

`code/run.sh` cho thấy ba điều:

1. `javac` dịch `Hello.java` thành `Hello.class` (bắt đầu bằng `cafebabe`),
   `javap -c` cho xem bytecode, `java` chạy bytecode trên JVM.
2. `java Hello.java` dịch trong bộ nhớ rồi chạy luôn, cho cùng kết quả.
3. Cùng một bytecode `JitDemo`, chạy chỉ bằng trình thông dịch (`-Xint`) và
   chạy có JIT.

```bash
./code/run.sh
```

Kết quả chạy thật (JDK 21.0.13.1, Linux):

```
== 1. javac: Hello.java -> Hello.class ==
Hello.class
JitDemo.class
4 byte dau cua Hello.class: cafebabe
== Bytecode (javap -c) ==
...
  public static void main(java.lang.String[]);
    Code:
       0: getstatic     #7                  // Field java/lang/System.out:Ljava/io/PrintStream;
       3: ldc           #13                 // String Xin chao tu JVM!
== java: JVM chay bytecode ==
Xin chao tu JVM!
He dieu hanh: Linux
Phien ban Java: 21.0.13.1
== 2. java Hello.java: dich trong bo nho roi chay ==
Xin chao tu JVM!
He dieu hanh: Linux
Phien ban Java: 21.0.13.1
== 3. Cung bytecode: chi thong dich (-Xint) vs co JIT ==
-Xint : result=3999997 time_ms=677
JIT   : result=3999997 time_ms=71
PASS
```

Cùng một bytecode, cùng kết quả `3999997`, nhưng có JIT thì nhanh hơn khoảng 9
lần (677 ms so với 71 ms; con số thay đổi theo máy). Đây là cách Java giữ được
cả "chạy mọi nơi" lẫn "hiệu năng cao".

Copy đúng file `Hello.class` sang Windows hay macOS có JVM, nó vẫn chạy, chỉ
dòng "He dieu hanh" đổi theo máy.

# Lỗi hay gặp

- **Nhầm Java với JavaScript.** Hai ngôn ngữ khác hẳn nhau, chỉ giống tên. Như
  "car" và "carpet".
- **Nghĩ "Java chậm".** Đúng lúc khởi động và với Java những năm 1990. Khi đã
  chạy lâu, nhờ JIT, Java rất nhanh (demo: nhanh gấp khoảng 9 lần khi bật JIT).
- **Nghĩ "Java đã chết".** Java vẫn ra bản mới mỗi 6 tháng (Java 27 tháng
  09/2026).
- **Cài JRE rồi không dịch được code.** Muốn viết code cần **JDK** (có `javac`).
- **Gõ `java Hello.class`.** Sai: lệnh đúng là `java Hello` (tên lớp, không có
  đuôi), hoặc `java Hello.java` (file mã nguồn).
- **Học bản Java quá cũ.** Nên học trên bản LTS mới (21 hoặc 25); vẫn nên biết
  Java 8 vì nhiều công ty còn dùng.

# Tóm tắt

- Java = ngôn ngữ + JVM. Dịch một lần ra bytecode, JVM chạy ở mọi nơi.
- Java sinh ra để giải bài toán: **nhiều loại máy, lỗi bộ nhớ, code lạ từ
  mạng, C++ phức tạp, cần làm nhiều việc cùng lúc**.
- Giải bằng: bytecode + JVM (di động); không con trỏ + GC + kiểm tra mảng +
  kiểu tĩnh (vững chắc); verifier + class loader (an toàn); cú pháp kiểu C bỏ
  phần khó (đơn giản); `Thread` có sẵn (đa luồng); JIT (hiệu năng).
- Đường chạy: `javac` → `.class` → class loader → verify → thông dịch → JIT
  (C1, C2) → mã máy; GC dọn heap.
- Nhược điểm (khởi động chậm, tốn RAM, dài dòng) là cái giá có chủ đích của
  triết lý đó.
- 1991 Green Project → 1996 JDK 1.0 → 2006 OpenJDK → 2010 Oracle → 2018 nhịp 6
  tháng → LTS 8, 11, 17, 21, 25 → Java 27 (09/2026).

Bài kế tiếp: `001-jdk-setup` — cài JDK và IDE.
