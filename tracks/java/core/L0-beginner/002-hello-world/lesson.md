---
title: "Chương trình đầu tiên"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/001-jdk-setup
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, first program
  - https://thinkjava.org/  # Think Java 2e, ch. 1.3 The Hello World Program (pp. 3–4), 1.4 Compiling Java Programs (pp. 5–7)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.1 The Basic Java Application (pp. 20–25)
  - https://openjdk.org/jeps/512  # JEP 512: Compact Source Files and Instance Main Methods, delivered in JDK 25
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết chương trình Java đầu tiên in thông điệp ra màn hình.
2. Dịch bằng `javac` rồi chạy bằng `java`, hiểu bước giữa hai bước.
3. Phân biệt file `.java` (mã nguồn) và file `.class` (bytecode).
4. Giải thích vai trò của `public static void main` và `System.out.println`.
5. Phân biệt `print` và `println`, dùng ký tự thoát `\n` và `\"`.
6. Chạy thẳng mã nguồn bằng `java Hello.java` (chế độ nguồn, JDK 11+).

# Giải thích

Bài 001 đã cài JDK và IDE. Bài này dùng những công cụ đó để viết, dịch và chạy chương trình đầu tiên.

## 1. Chương trình đầu tiên: "Xin chào, thế giới!"

Mọi chương trình Java bắt đầu từ một **lớp** (`class`) chứa hàm `main`. JVM gọi hàm `main` đầu tiên khi chạy.

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Xin chào, thế giới!");
    }
}
```

**Lý do từng quyết định:**

- `public class Hello` — lớp tên `Hello`, nên file phải tên `Hello.java` (hoa thường quan trọng, tên phải khớp).
- `public static void main(String[] args)` — hàm bắt đầu chạy. JVM gọi hàm này; `public` để gọi được ngoài lớp, `static` để gọi không cần tạo đối tượng, `void` không trả về giá trị, `String[] args` nhận tham số từ dòng lệnh.
- `System.out.println(...)` — in một dòng ra màn hình rồi xuống dòng.
- Mỗi lệnh kết thúc bằng `;`; `//` là comment, Java bỏ qua.

Ghi chú về phiên bản: Java 25 (LTS, khuyến khích cài ở bài 001) cũng cho phép viết ngắn gọn hơn là `void main() { IO.println(...); }` (xem https://openjdk.org/jeps/512). Khóa học này dùng dạng cổ điển ở trên vì nó chạy trên JDK 21 và các bản cũ hơn.

## 2. Hai bước: `javac` rồi `java`

```
Hello.java --javac--> Hello.class --java--> JVM --chạy-->
 (mã nguồn)          (bytecode)
```

- `javac Hello.java`: đọc mã nguồn, kiểm tra cú pháp và kiểu. Có lỗi thì dừng ngay, chưa chạy gì. Không lỗi thì tạo `Hello.class` lưu **bytecode** (lệnh cho JVM, không phải cho chip thật). Mọi file `.class` bắt đầu bằng 4 byte `cafebabe`.
- `java Hello`: khởi động JVM, nạp `Hello.class`, bắt đầu từ hàm `main`. Chú ý: `java` nhận **tên lớp** (`Hello`), không nhận tên file (`Hello.class` hay `Hello.java`).

File `.class` chứa bytecode, không phải mã máy của một chip cụ thể. Cùng một bytecode chạy được trên Windows, macOS, Linux nếu có JVM.

**Vì sao quan trọng?** Hiểu hai bước giúp bạn sửa lỗi khi chương trình không chạy: lỗi ở bước dịch (sau `javac`) khác lỗi ở bước chạy (sau `java`).

## 3. Chạy thẳng mã nguồn (chế độ nguồn)

Từ Java 11 (JEP 330), JVM có thể dịch mã nguồn trong bộ nhớ và chạy ngay, không tạo file `.class`:

```
java Hello.java
```

Kết quả giống hệt `javac Hello.java` rồi `java Hello`. Tiện cho thử nghiệm nhanh, nhưng chương trình thực tế vẫn lưu vào file `.java` và dịch bằng `javac`.

## 4. `print` vs `println` và ký tự thoát

- `System.out.print(...)` in nội dung **không** xuống dòng.
- `System.out.println(...)` in nội dung rồi **xuống dòng**.
- Ký tự thoát bắt đầu bằng `\`: `\n` xuống dòng, `\"` dấu nháy kép bên trong chuỗi, `\\` dấu gạch ngược.

```java
System.out.print("Dòng 1: ");
System.out.println("Chào bạn!");
System.out.println("Tôi nói \"Chào bạn!\"");
```

Kết quả:

```
Dòng 1: Chào bạn!
Tôi nói "Chào bạn!"
```

# Ví dụ

## I Do — ví dụ mẫu: in "Xin chào, thế giới!"

Tôi tạo file `Hello.java` chứa chương trình in thông điệp đầu tiên:

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Xin chào, thế giới!");
    }
}
```

**Lý do từng quyết định:**

- `public class Hello` — lớp tên `Hello`, nên file phải tên `Hello.java` (hoa thường quan trọng, tên phải khớp).
- `public static void main(String[] args)` là hàm bắt đầu chạy; JVM gọi hàm này đầu tiên.
- `System.out.println("Xin chào, thế giới!")` in dòng thông điệp ra màn hình và xuống dòng.
- Mỗi lệnh kết thúc bằng `;`.

Dịch và chạy:

```
javac Hello.java
java Hello
```

Kết quả:

```
Xin chào, thế giới!
```

## We Do — cùng làm: in hai dòng

Tôi bắt đầu chương trình in hai dòng, để chỗ trống cho bạn điền:

```java
public class TwoLines {
    public static void main(String[] args) {
        System.out.print("Dòng 1: ");
        System.out.println("Chào bạn!");
        System.out.print("Dòng 2: ");
        System.out.println(____);   // BẠN ĐIỀN: thông điệp thứ hai
    }
}
```

**Gợi ý:** thông điệp được đặt trong nháy kép `"..."`. `print` in không xuống dòng; `println` in và xuống dòng.

Đáp án (điền vào chỗ trống):

```java
        System.out.println("Tạm biệt!");
```

Kết quả khi chạy:

```
Dòng 1: Chào bạn!
Dòng 2: Tạm biệt!
```

**Kiểm tra trước khi tự làm:** Bạn đã hiểu `print` không xuống dòng còn `println` xuống dòng? Nếu chưa, xem lại phần We Do.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `NameCard.java`: in ba dòng làm thẻ tên: dòng 1 là `**********`, dòng 2 là `*  Tan  *`, dòng 3 là `**********` (dùng `println`).
2. `Quote.java`: in một câu nói dùng dấu thoát: `Tôi nói "Xin chào!"` (dùng `\"` trong chuỗi).
3. `Box.java`: in một hộp chữ cái nhỏ dùng `print` và `println` (ví dụ 3 dòng, mỗi dòng bắt đầu và kết thúc bằng `|`).
4. (**Thử thách**) Dùng `jshell`: gõ `System.out.println("Xin chào!");` rồi gõ `/exit` để thoát.

# Lỗi hay gặp

- **Gõ `java Hello.class`.**
  - Sai: `java Hello.class`.
  - Thông báo lỗi thực: `Error: Could not find or load main class Hello.class`.
  - Vì sao: `java` nhận tên lớp, không nhận tên file `.class`.
  - Sửa: `javac Hello.java` rồi `java Hello` (hoặc `java Hello.java` trên JDK 11+).

- **Chạy `java` trước khi `javac`.**
  - Sai: `java Hello` chưa có `Hello.class`.
  - Thông báo lỗi thực: `Error: Could not find or load main class Hello`.
  - Vì sao: cần file `.class` do `javac` tạo ra trước.
  - Sửa: chạy `javac Hello.java` trước, mới chạy `java Hello`.

- **Tên file không khớp tên lớp.**
  - Sai: file `hello.java` chứa lớp `Hello`.
  - Thông báo lỗi thực: `error: class Hello is public, should be declared in a file named Hello.java`.
  - Vì sao: Java yêu cầu tên file phải khớp chính xác tên lớp công khai.
  - Sửa: đổi tên file thành `Hello.java`.

- **Viết sai tên phương thức in.**
  - Sai: `System.out.Println("Xin chào");` (viết hoa P).
  - Thông báo lỗi thực: `error: cannot find symbol\n  symbol:   method Println(java.lang.String)`.
  - Vì sao: Java phân biệt hoa thường, tên đúng là `println` (viết thường hết).
  - Sửa: viết `System.out.println(...)`.

# Tóm tắt

- Chương trình Java = lớp chứa hàm `main`; JVM gọi `main` đầu tiên.
- `javac` dịch `.java` thành `.class` (bytecode); `java` chạy bytecode (nhận tên lớp, không nhận tên file).
- `System.out.println` in một dòng và xuống dòng; `print` in không xuống dòng.
- Từ Java 11: `java Hello.java` chạy thẳng mã nguồn.
- Ký tự thoát: `\n` xuống dòng, `\"` nháy kép, `\\` gạch ngược.
- Tên file phải khớp tên lớp; mỗi lệnh kết thúc bằng `;`.

Bài kế tiếp: `003-variables-and-types` — khai báo biến, phân biệt kiểu nguyên thủy và `final`.
