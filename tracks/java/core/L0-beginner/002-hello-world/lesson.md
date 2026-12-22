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
2. Dịch bằng `javac`, chạy bằng `java`, và phân biệt file `.java` (mã nguồn) với file `.class` (bytecode).
3. Giải thích vai trò của `public static void main` và `System.out.println`.
4. Phân biệt `print` và `println`, dùng ký tự thoát `\n` và `\"`.
5. Chạy thẳng mã nguồn bằng `java Hello.java`, và đọc được `main` dạng gọn của Java 25.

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

## 2. Hai bước: `javac` rồi `java`

```
Hello.java --javac--> Hello.class --java--> JVM --chạy-->
 (mã nguồn)          (bytecode)
```

- `javac Hello.java`: đọc mã nguồn, kiểm tra cú pháp và kiểu. Có lỗi thì dừng ngay, chưa chạy gì. Không lỗi thì tạo `Hello.class` lưu **bytecode** (lệnh cho JVM, không phải cho chip thật). Mọi file `.class` bắt đầu bằng 4 byte `cafebabe`.
- `java Hello`: khởi động JVM, nạp `Hello.class`, bắt đầu từ hàm `main`. Chú ý: để chạy file đã dịch, viết **tên lớp** (`Hello`), không thêm đuôi `.class`.

File `.class` chứa bytecode, không phải mã máy của một chip cụ thể. Cùng một bytecode chạy được trên Windows, macOS, Linux nếu có JVM.

**Vì sao quan trọng?** Hiểu hai bước giúp bạn sửa lỗi khi chương trình không chạy: lỗi ở bước dịch (sau `javac`) khác lỗi ở bước chạy (sau `java`).

## 3. Chạy thẳng mã nguồn (chế độ nguồn)

Từ Java 11 (JEP 330), JVM có thể dịch mã nguồn trong bộ nhớ và chạy ngay, không tạo file `.class`:

```
java Hello.java
```

Kết quả giống hệt `javac Hello.java` rồi `java Hello`. Tiện cho thử nghiệm nhanh, nhưng chương trình thực tế vẫn lưu vào file `.java` và dịch bằng `javac`.

## 4. `main` dạng gọn của Java 25

Từ Java 25 (JEP 512), chương trình nhỏ không cần khai báo lớp và không cần `public static`:

```java
void main() {
    IO.println("Xin chào, thế giới!");
}
```

Lưu vào `HelloCompact.java` rồi chạy `java HelloCompact.java` trên JDK 25 trở lên. Trên JDK 21, đoạn này báo lỗi, nên nó không nằm trong `run.sh`.

Khóa học vẫn viết dạng đầy đủ ở mục 1 vì hai lý do: nó chạy trên mọi phiên bản, và hầu hết code Java bạn gặp khi đi làm đều viết như vậy. Gặp dạng gọn thì chỉ cần nhận ra: đây vẫn là hàm `main`, JVM vẫn bắt đầu từ đó.

## 5. `print` vs `println` và ký tự thoát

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

In đúng hai dòng: `Dòng 1: Chào bạn!` và `Dòng 2: Tạm biệt!`. Hai lệnh đầu đã viết sẵn. Gợi ý: nhìn xem sau `Dòng 2: ` có xuống dòng không để chọn lệnh in.

Chép khung dưới đây vào `TwoLines.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
public class TwoLines {
    public static void main(String[] args) {
        System.out.print("Dòng 1: ");
        System.out.println("Chào bạn!");
        System.out.____("Dòng 2: ");
        System.out.println(____);
    }
}
```

Đáp án (`code/TwoLines.java`):

```java
public class TwoLines {
    public static void main(String[] args) {
        System.out.print("Dòng 1: ");
        System.out.println("Chào bạn!");
        System.out.print("Dòng 2: ");
        System.out.println("Tạm biệt!");
    }
}
```

Kết quả:

```
Dòng 1: Chào bạn!
Dòng 2: Tạm biệt!
```

Nếu điền `println` vào chỗ đầu, `Tạm biệt!` sẽ rơi xuống dòng thứ ba.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `NameCard.java`: in ba dòng làm thẻ tên: dòng 1 là `**********`, dòng 2 là `*  Tan   *`, dòng 3 là `**********` (dùng `println`).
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
  - Thông báo lỗi thực: `error: cannot find symbol\n  symbol:   method Println(String)`.
  - Vì sao: Java phân biệt hoa thường, tên đúng là `println` (viết thường hết).
  - Sửa: viết `System.out.println(...)`.

# Tóm tắt

- Chương trình Java = lớp chứa hàm `main`; JVM gọi `main` đầu tiên.
- `javac` dịch `.java` thành `.class` (bytecode); `java` chạy bytecode (nhận tên lớp, không nhận tên file).
- `System.out.println` in một dòng và xuống dòng; `print` in không xuống dòng.
- Từ Java 11: `java Hello.java` chạy thẳng mã nguồn. Từ Java 25: có thêm `void main()` dạng gọn.
- Ký tự thoát: `\n` xuống dòng, `\"` nháy kép, `\\` gạch ngược.
- Tên file phải khớp tên lớp; mỗi lệnh kết thúc bằng `;`.

Bài kế tiếp: `003-variables-and-types` — khai báo biến, phân biệt kiểu nguyên thủy và `final`.
