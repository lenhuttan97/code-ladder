---
title: "Biến và kiểu dữ liệu"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/002-hello-world
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, variables and types
  - https://thinkjava.org/  # Think Java 2e, ch. 2 Variables and Operators (pp. 17–32)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.2 Variables and the Primitive Types (pp. 23–28), 2.2.4 Strings (pp. 27–28)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo biến và gán giá trị (`int`, `double`, `boolean`, `char`, `String`).
2. Phân biệt kiểu nguyên thủy và `String`, biết khi nào dùng nháy kép và nháy đơn.
3. Dùng `final` cho biến không được phép đổi giá trị.
4. Dự đoán output của biểu thức số thực và số nguyên (chia lấy phần nguyên).

# Giải thích

Bài 002 đã viết chương trình đầu tiên với `main` và `println`. Bài này chuyển đến **biến** — ô nhớ lưu dữ liệu trong chương trình.

## 1. Biến: khai báo và gán

Biến là tên của một ô nhớ. Mỗi biến có một **kiểu** xác định giá trị nào được lưu.

```java
String name = "An";
int age = 15;
double score = 8.5;
boolean passed = true;
char letter = 'A';
```

**Lý do từng dòng:**

- `String` — chuỗi ký tự, đặt trong nháy kép `"..."` (ví dụ `"An"`).
- `int` — số nguyên (ví dụ `15`, `-5`).
- `double` — số thực (ví dụ `8.5`).
- `boolean` — logic `true` hoặc `false`.
- `char` — một ký tự duy nhất, đặt trong nháy đơn `'...'` (ví dụ `'A'`).

Khai báo trước khi dùng. Gán bằng `=`. Biến phải được gán lần đầu (khởi tạo) trước khi đọc.

## 2. Kiểu nguyên thủy và String

Java có 8 kiểu nguyên thủy (`byte`, `short`, `int`, `long`, `float`, `double`, `char`, `boolean`). `String` không phải kiểu nguyên thủy; nó là tên của một lớp, nên viết hoa chữ cái đầu.

`"A"` (String, nháy kép) khác `'A'` (char, nháy đơn). `"123"` là chuỗi ba ký tự, không phải số `123`.

**Vì sao quan trọng?** Biến chỉ nhận đúng kiểu được khai báo. Gán `"123"` cho biến `int` sẽ bị lỗi.

## 3. final: biến không được phép đổi

`final` đánh dấu biến không được phép gán lại giá trị sau khi khởi tạo.

```java
final double PI = 3.14159;
```

Dùng `final` cho số cố định (pi, thuế, giá…) để tránh đổi nhầm.

## 4. Chia số nguyên và số thực

`59 / 60` với hai toán hạng `int` cho `0` (chia lấy phần nguyên, làm tròn về 0), không phải `0.9833`. Muốn lấy số thực, phải có một toán hạng `double`: `59.0 / 60` hoặc `minute * 100.0 / 60`.

`1 / 3` với hai `int` cho `0`, gán cho `double` vẫn là `0.0`. Dùng `1.0 / 3.0` để lấy `0.333…`.

# Ví dụ

## I Do — ví dụ mẫu: in giờ

```java
public class Clock {
    public static void main(String[] args) {
        int hour = 11;
        int minute = 59;
        System.out.print("Giờ hiện tại là ");
        System.out.print(hour);
        System.out.print(":");
        System.out.println(minute);
    }
}
```

**Lý do:** `hour` và `minute` là `int`; `print` in không xuống dòng để chúng nằm trên một dòng; cuối cùng `println` xuống dòng.

Kết quả:

```
Giờ hiện tại là 11:59
```

## We Do — cùng làm: phần trăm giờ đã qua

Đã 59 phút trôi qua, tức là bao nhiêu phần trăm của một giờ? In hai lần: lần đầu là số nguyên `98`, lần sau là số thực `98.33…`. Gợi ý: `minute / 60` cho `0`, nên phải nhân với 100 trước khi chia; muốn ra số thực thì một toán hạng phải là `double`.

Chép khung dưới đây vào `PercentHour.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
public class PercentHour {
    public static void main(String[] args) {
        int minute = 59;
        System.out.print("Phần trăm giờ đã qua (số nguyên): ");
        System.out.println(____);
        System.out.print("Phần trăm giờ đã qua (số thực): ");
        System.out.println(____);
    }
}
```

Đáp án (`code/PercentHour.java`):

```java
public class PercentHour {
    public static void main(String[] args) {
        int minute = 59;
        System.out.print("Phần trăm giờ đã qua (số nguyên): ");
        System.out.println(minute * 100 / 60);
        System.out.print("Phần trăm giờ đã qua (số thực): ");
        System.out.println(minute * 100.0 / 60);
    }
}
```

Kết quả:

```
Phần trăm giờ đã qua (số nguyên): 98
Phần trăm giờ đã qua (số thực): 98.33333333333333
```

Hai biểu thức chỉ khác `100` và `100.0`, nhưng kết quả khác kiểu: chia hai `int` thì mất phần lẻ, có một `double` thì giữ lại.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `SumTwo.java`: khai báo `int a = 7; int b = 3;` và in tổng `a + b` (kết quả `10`).
2. `CirclePerimeter.java`: khai báo `double r = 5.0;` và in chu vi `2 * 3.14 * r` (kết quả `31.400000000000002` — kiểu `double` lưu số gần đúng, không chính xác tuyệt đối; chi tiết sau).
3. `VatDisplay.java`: khai báo `final double VAT = 0.1;` và in `VAT` (kết quả `0.1`).
4. `BoolDisplay.java`: khai báo `boolean passed = true;` và in kèm nhãn (kết quả `Đã đậu: true`).

# Lỗi hay gặp

- **Gán số thực cho biến int.**
  - Sai: `int x = 1.1;`.
  - Thông báo lỗi thực: `error: incompatible types: possible lossy conversion from double to int`.
  - Vì sao: biến `int` chỉ nhận số nguyên, không nhận số thực.
  - Sửa: `double x = 1.1;` hoặc `int x = 1;`.

- **Chia hai số nguyên hy vọng lấy số thực.**
  - Sai: `double y = 1 / 3;` (kết quả `0.0`).
  - Thông báo lỗi thực: không có lỗi trình biên dịch; lỗi sai logic (kết quả `0.0` không phải `0.333…`).
  - Vì sao: `1 / 3` là chia nguyên kết quả `0`, sau đó gán cho `double` thành `0.0`.
  - Sửa: `double y = 1.0 / 3.0;`.

- **Nhầm chuỗi `"123"` với số `123`.**
  - Sai: `int number = "123";`.
  - Thông báo lỗi thực: `error: incompatible types: String cannot be converted to int`.
  - Vì sao: `"123"` là chuỗi (nháy kép), không phải số.
  - Sửa: `int number = 123;` (số thực tế) hoặc `String number = "123";` (chuỗi).

- **Gán lại biến final.**
  - Sai (xem `FinalReassign.java`):
    ```java
    final double PI = 3.14;
    PI = 3.14159;
    ```
  - Thông báo lỗi thực: `error: cannot assign a value to final variable PI`.
  - Vì sao: `final` không được phép gán lại.
  - Sửa: xóa dòng gán lại, hoặc xóa từ khóa `final` nếu cần thay đổi.

- **Tên biến là từ khóa.**
  - Sai: `int int = 5;` hoặc `int class = 1;`.
  - Thông báo lỗi thực: `error: not a statement`, kèm `error: ';' expected`.
  - Vì sao: `int`, `class`, … là từ khóa, không được dùng làm tên biến.
  - Sửa: đổi tên biến (ví dụ `int number = 5;`).

# Tóm tắt

- Biến = tên ô nhớ, mỗi biến có kiểu; khai báo trước khi dùng, gán bằng `=`.
- Kiểu nguyên thủy: `int`, `double`, `boolean`, `char`…; `String` là chuỗi, viết hoa đầu.
- `"A"` (String) khác `'A'` (char); `"123"` không phải số `123`.
- `final` = biến không được gán lại.
- Chia hai `int` lấy phần nguyên (`59/60 = 0`); có toán hạng `double` mới lấy số thực.

Bài kế tiếp: `004-mini-project-java-basics` — dùng JDK, biến, kiểu để xây chương trình tính toán console.
