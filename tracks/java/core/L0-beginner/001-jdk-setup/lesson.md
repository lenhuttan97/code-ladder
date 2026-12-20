---
title: "Cài đặt JDK và IDE lần đầu"
track: java/core
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, getting started
  - https://adoptium.net/  # Adoptium Temurin OpenJDK download
  - https://www.oracle.com/java/technologies/java-se-support-roadmap.html  # Oracle Java SE support roadmap (LTS: 8, 11, 17, 21, 25)
  - https://openjdk.org/projects/jdk/25/  # OpenJDK JDK 25 (LTS, GA thang 9/2025)
  - https://openjdk.org/projects/jdk/27/  # OpenJDK JDK 27 (GA 2026/09/15, không LTS)
  - https://dev.java/download/  # dev.java download
  - https://thinkjava.org/  # Think Java 2e, ch. 1 Computer Programming (pp. 1–16), ch. 2 Variables and Operators (pp. 17–32)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2 Names and Things (pp. 19–74), esp. 2.6 Programming Environments
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích khác nhau của JDK, JRE, JVM và nói tại sao viết code cần JDK.
2. Tải và cài đặt JDK LTS (OpenJDK / Temurin), chọn phiên bản phù hợp.
3. Kiểm tra cài đặt bằng `java -version` và `javac -version`.
4. Mở IntelliJ IDEA Community, tạo project Java đầu tiên và chạy được.
5. Dùng `jshell` để thử từng lệnh Java mà không cần tạo file.

# Giải thích

Bài 000 giải thích Java là gì và cách JVM chạy bytecode. Bài này tập trung vào **công cụ** bạn cần để tự viết và chạy code Java trên máy mình.

## 1. JDK, JRE, JVM

Java không chỉ là ngôn ngữ, đi kèm máy ảo (JVM) để chạy bytecode.

| Tên | Là gì | Dùng làm gì |
|---|---|---|
| JVM | Máy ảo chạy bytecode | Chạy chương trình Java đã được dịch |
| JRE | JVM + thư viện chuẩn, đủ để **chạy** | Chạy chương trình Java đã có sẵn |
| JDK | JRE + công cụ (`javac`, `java`, `javap`, `jshell`…), đủ để **viết và dịch** | Viết, dịch và chạy Java |

Muốn **viết** code thì cần **JDK** (có `javac`). Chỉ cần **chạy** chương trình đã có thì JRE là đủ.

Lưu ý: từ Java 11, Oracle và Adoptium không cung cấp riêng bộ JRE để người học cài — bạn tải **JDK** (có cả `javac` và `java`).

## 2. Chọn phiên bản JDK

Java ra bản mới mỗi 6 tháng (tháng 3 và tháng 9). **Chỉ các bản LTS** (Long-Term Support, hỗ trợ dài hạn) được bảo trì nhiều năm, phù hợp học tập và hệ thống doanh nghiệp:

- LTS: **8, 11, 17, 21, 25**.
- LTS mới nhất: **Java 25** (GA tháng 9/2025) — khuyến khích cài bản này.
- Bản mới nhất khi viết bài: **Java 27** (GA 15/09/2026, không phải LTS).

Máy trong dự án chạy **OpenJDK 21.0.13.1** (cũng là LTS). Code ở bài này biên dịch được trên JDK 21 và các bản mới hơn.

Nguồn tải miễn phí: OpenJDK, hoặc **Adoptium Temurin** (https://adoptium.net/). Trang web phát hiện hệ điều hành và CPU, bạn chỉ cần bấm "Latest release".

## 3. Cài đặt

- **Linux (Ubuntu/Debian):** `sudo apt update && sudo apt install openjdk-21-jdk` (hoặc `openjdk-25-jdk` nếu có sẵn) hoặc tải Temurin về giải nén.
- **Windows / macOS:** tải installer từ Adoptium, bấm **Next đến hết**, với cài đặt mặc định `javac` và `java` được thêm vào `PATH`.

Sau khi cài, mở cửa sổ lệnh (Terminal / cmd) và chạy:

```
java -version
javac -version
```

Kết quả muốn thấy (trên máy dự án):

```
openjdk version "21.0.13.1" 2026-11-17
...
javac 21.0.13.1
```

Nếu thấy `Command not found: java`, Java chưa được cài, hoặc `PATH` chưa trỏ tới thư mục `bin` của JDK.

## 4. Lỗi thường gặp: nhiều JDK cùng lúc

Trên máy đã có một JDK cũ, bạn cài thêm JDK mới, nhưng `java -version` vẫn hiện phiên bản cũ.

```
openjdk version "11.0.x"   (muốn thấy 21 hoặc 25)
```

Vì sao: `PATH` trỏ tới thư mục `bin` của JDK cũ trước, nên lệnh `java` dùng bản cũ.

Sửa: kiểm tra `echo $PATH` (Linux/macOS) hoặc `%PATH%` (Windows), đưa thư mục `bin` của JDK mới lên đầu, rồi mở lại cửa sổ lệnh.

## 5. IDE: IntelliJ IDEA Community Edition

IntelliJ IDEA có phiên bản **Community** (miễn phí) đủ cho học tập. Bước đầu:

1. Tải và cài IntelliJ IDEA Community.
2. Mở → **New Project** → Java, chọn JDK đã cài (21 hoặc 25).
3. Tạo lớp mới (ví dụ `Hello`), viết `main`, bấm chạy.
4. IntelliJ tự động dịch (`javac`) và chạy (`java`) khi bạn bấm nút chạy, bạn không cần gõ lệnh tay.

Ngoài ra, từ Java 9 có **`jshell`**: gõ từng dòng Java và thấy kết quả ngay, không cần tạo file `.java`:

```
jshell> System.out.println("Xin chào!");
Xin chào!
```

Dùng `jshell` để thử nghiệm, nhưng chương trình thực tế vẫn lưu vào file `.java`.

# Ví dụ

## I Do — kiểm tra cài đặt: in "Cài đặt JDK thành công!"

Tôi tạo file `Hello.java` làm kiểm tra nhanh cài đặt:

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Cài đặt JDK thành công!");
    }
}
```

Dịch và chạy:

```
javac Hello.java
java Hello
```

Kết quả:

```
Cài đặt JDK thành công!
```

Nếu thấy dòng trên, JDK đã cài đúng và bạn có thể viết, dịch, chạy Java.

## We Do — cùng làm: in tên và tuổi

Tôi bắt đầu một chương trình in tên và tuổi, để chỗ trống cho bạn điền:

```java
public class PersonInfo {
    public static void main(String[] args) {
        String name = "An";                // đã điền
        int age = ____;                    // BẠN ĐIỀN: số tuổi (ví dụ 15)
        System.out.print("Tên: ");         // đã điền
        System.out.print(name);            // đã điền
        System.out.print(", tuổi: ");      // đã điền
        System.out.println(____);          // BẠN ĐIỀN: biến age
    }
}
```

**Gợi ý:** `age` là kiểu `int`, gán giá trị số không cần nháy. Lệnh in biến chỉ cần viết tên biến.

Đáp án (điền vào hai chỗ `____`):

```java
        int age = 15;
        ...
        System.out.println(age);
```

Kết quả khi chạy (với age = 15):

```
Tên: An, tuổi: 15
```

**Kiểm tra trước khi tự làm:** Bạn đã viết được tên và tuổi trên một dòng? Nếu chưa, xem lại phần We Do một lần nữa.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. Viết chương trình in ra chào bạn: `Chào bạn, [tên]!` với tên bạn gán vào biến `name`.
2. Viết chương trình khai báo hai biến `int a = 7; int b = 3;` và in ra tổng `a + b`.
3. Viết chương trình khai báo `double pi = 3.14;` và in ra chu vi đường tròn bán kính 5: `2 * pi * 5`.
4. (**Thử thách**) Dùng `jshell`: gõ `10 + 5 * 2` và xem kết quả, sau đó gõ `/exit` để thoát.

# Lỗi hay gặp

- **`java -version` hiện phiên bản JDK cũ.**
  - Sai: máy có JDK 11, cài thêm JDK 21, nhưng `java -version` vẫn hiện bản 11.
  - Thông báo lỗi thực: `openjdk version "11.0.x"` (muốn thấy 21 hoặc 25).
  - Vì sao: `PATH` trỏ tới thư mục `bin` của JDK cũ trước.
  - Sửa: đưa thư mục `bin` của JDK mới lên đầu `PATH`, rồi mở lại cửa sổ lệnh.

- **Tên file không khớp tên lớp.**
  - Sai: file tên `hello.java` nhưng lớp trong file tên `Hello`.
  - Thông báo lỗi thực: `error: class Hello is public, should be declared in a file named Hello.java`.
  - Vì sao: Java yêu cầu tên file phải khớp chính xác tên lớp công khai (hoa thường quan trọng).
  - Sửa: đổi tên file thành `Hello.java`.

- **Quên dấu chấm phẩy.**
  - Sai: `System.out.println("Xin chào")` thiếu `;` ở cuối.
  - Thông báo lỗi thực: `error: ';' expected`.
  - Vì sao: mỗi lệnh Java phải kết thúc bằng `;`.
  - Sửa: thêm `;` vào cuối lệnh.

# Tóm tắt

- JDK = JRE + công cụ viết/dịch (`javac`); JRE chỉ chạy; JVM chạy bytecode. Từ Java 11 không có bộ JRE riêng để cài — tải JDK.
- Chọn LTS (Java 25 khuyến khích; Java 21 trên máy dự án cũng LTS). Java 27 là bản mới nhất (không LTS).
- Kiểm tra: `java -version`, `javac -version`.
- IDE miễn phí: IntelliJ IDEA Community Edition; thử nhanh: `jshell`.
- Tên file phải khớp tên lớp; mỗi lệnh kết thúc bằng `;`.

Bài kế tiếp: `002-hello-world` — cấu trúc lớp/hàm `main` chi tiết, `javac` sau `java`, `print` vs `println`, ký tự thoát `\n` và `\"`.
