---
title: "Xử lý chuỗi"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/005-operators
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, strings
  - https://thinkjava.org/  # Think Java 2e, ch. 6 Loops and Strings (pp. 89–104)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.3.3 Operations on Strings (pp. 34–37)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nối chuỗi bằng toán tử `+`.
2. Lấy phần của chuỗi bằng phương thức `substring`.
3. So sánh hai chuỗi dùng phương thức `equals` (không dùng `==`).
4. Định dạng xuất ra màn hình bằng `String.format` và `System.out.printf`.

# Giải thích

Bài 005 đã học toán tử. Bài này chuyển đến **chuỗi** (`String`) — kiểu dùng để lưu văn bản, và các thao tác phổ biến nhất với chuỗi.

## 1. Nối chuỗi

Dấu `+` giữa hai chuỗi (hoặc chuỗi và số) nối chúng lại thành một chuỗi.

```java
String first = "Nguyễn";
String last = "An";
String full = first + " " + last;
System.out.println(full);
```

Kết quả:

```
Nguyễn An
```

Dấu `+` giữa chuỗi và số tự động chuyển số thành chuỗi (xem bài 004, 005).

## 2. Cắt chuỗi bằng `substring`

Phương thức `substring(start, end)` lấy phần từ chỉ số `start` đến trước chỉ số `end`. Chỉ số bắt đầu từ `0`.

```java
String text = "Xin chào";
System.out.println(text.substring(0, 3));   // Xin
System.out.println(text.substring(4));      // chào (từ chỉ số 4 đến hết)
```

**Quan trọng:** `substring(a, b)` không bao gồm chỉ số `b`; gọi `substring` ngoài phạm vi chuỗi sẽ bị lỗi.

## 3. So sánh chuỗi dùng `equals`

`==` so sánh hai biến có trỏ đến cùng vùng nhớ không, không so sánh nội dung chuỗi. Với hai chuỗi viết sẵn trong code (literal) như `"Xin chào"`, Java chỉ giữ một bản trong vùng nhớ chung gọi là *string pool*, nên `a == b` có thể in `true`. Nhưng chuỗi tạo lúc chạy bằng `new String("Xin chào")` là đối tượng mới, nên `==` in `false`. Để so sánh, luôn dùng `equals`.

```java
String a = "Xin chào";
String b = "Xin chào";
System.out.println(a == b);   // true (cùng một bản trong string pool)

String c = new String("Xin chào");
System.out.println(a == c);   // false (đối tượng mới khác nhau)
```

Chạy thử trong `StringEquals.java`.

**Quan trọng:** Luôn dùng `a.equals(b)` để so sánh hai chuỗi, không dùng `a == b`.

## 4. Định dạng xuất ra màn hình

`String.format` tạo chuỗi định dạng; `System.out.printf` định dạng rồi in luôn ra màn hình.

```java
String name = "An";
int age = 15;
System.out.printf("Tên: %s, tuổi: %d%n", name, age);
```

`%s` thay chuỗi, `%d` thay số nguyên, `%n` xuống dòng.

# Ví dụ

## I Do — ví dụ mẫu: in thông tin học sinh

```java
public class StudentInfo {
    public static void main(String[] args) {
        String fullName = "Nguyễn Văn An";
        String familyName = fullName.substring(0, 6);
        String givenName = fullName.substring(7);
        int age = 15;
        System.out.println("Họ: " + familyName);
        System.out.println("Tên đệm và tên: " + givenName);
        System.out.printf("Tuổi: %d%n", age);
    }
}
```

**Lý do từng bước:**

- `fullName.substring(0, 6)` lấy "Nguyễn" (chỉ số 0 đến trước 6).
- `fullName.substring(7)` lấy "Văn An" (từ chỉ số 7 đến hết).
- `printf` định dạng `Tuổi: 15`.

Dịch và chạy:

```
javac StudentInfo.java
java StudentInfo
```

Kết quả:

```
Họ: Nguyễn
Tên đệm và tên: Văn An
Tuổi: 15
```

## We Do — cùng làm: lấy tên đệm

Từ `"Trần Thị Bình"`, lấy ra `Thị`. Gợi ý: viết chỉ số dưới từng ký tự, bắt đầu từ 0, đếm cả dấu cách. Nhớ rằng chỉ số thứ hai **không** được lấy.

Chép khung dưới đây vào `MiddleName.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
public class MiddleName {
    public static void main(String[] args) {
        String fullName = "Trần Thị Bình";
        String middleName = fullName.substring(____, ____);
        System.out.println(____);
    }
}
```

Đáp án (`code/MiddleName.java`):

```java
public class MiddleName {
    public static void main(String[] args) {
        String fullName = "Trần Thị Bình";
        String middleName = fullName.substring(5, 8);
        System.out.println(middleName);
    }
}
```

Kết quả:

```
Thị
```

`Trần` chiếm chỉ số 0–3, dấu cách là 4, `Thị` là 5–7, nên viết `substring(5, 8)`. Độ dài đoạn lấy ra luôn bằng 8 − 5 = 3.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `Greeting.java`: nối chuỗi in "Xin chào, [tên]!".
2. `Initials.java`: lấy ký tự đầu của họ và tên (ví dụ "Nguyễn Văn An" → "NVA").
3. `Compare.java`: so sánh hai chuỗi bằng `equals` (in `true`/`false`).
4. `Format.java`: dùng `printf` in "Ngày: 20, tháng: 12, năm: 2026".

# Lỗi hay gặp

- **So sánh chuỗi bằng `==`.**
  - Sai: `if (name == "An") {...}` (câu lệnh `if` học ở bài 007; ở đây chỉ cần nhìn `==`; xem `StringEqualsBroken.java`).
  - Thông báo lỗi thực: không có lỗi trình biên dịch; nhưng kết quả sai (trả về `false` nếu hai chuỗi là đối tượng khác).
  - Vì sao: `==` so sánh vùng nhớ, không so sánh nội dung.
  - Sửa: `if (name.equals("An")) {...}`.

- **`substring` ngoài phạm vi.**
  - Sai: `text.substring(0, 100)` với `text` có 5 ký tự.
  - Thông báo lỗi thực: `java.lang.StringIndexOutOfBoundsException: Range [0, 100) out of bounds for length 5`.
  - Vì sao: chỉ số `100` vượt quá độ dài chuỗi.
  - Sửa: chỉ dùng chỉ số trong phạm vi độ dài chuỗi.

- **Tưởng `substring` sửa chuỗi gốc.**
  - Sai: `String s = "Xin"; s.substring(0, 1); System.out.println(s);` hy vọng in "X".
  - Thông báo lỗi thực: không có lỗi; in "Xin" (không thay đổi).
  - Vì sao: `String` không thể thay đổi (immutable); `substring` trả về chuỗi mới.
  - Sửa: `String s2 = s.substring(0, 1); System.out.println(s2);`.

# Tóm tắt

- `+` nối chuỗi (và số) thành một chuỗi.
- `substring(a, b)` lấy phần từ `a` đến trước `b`; chỉ số bắt đầu từ 0.
- Dùng `equals` để so sánh hai chuỗi; không dùng `==`.
- `printf` / `String.format` định dạng xuất ra (`%s` chuỗi, `%d` số nguyên, `%n` xuống dòng).
- `String` không thể thay đổi sau khi tạo.

Bài kế tiếp: `007-conditionals` — `if/else` và `switch-case`.
