---
title: "Toán tử"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/004-mini-project-java-basics
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, variables and operators
  - https://thinkjava.org/  # Think Java 2e, ch. 2 Variables and Operators (pp. 17–32)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.5 Details of Expressions (pp. 49–55)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng toán tử số học (`+`, `-`, `*`, `/`, `%`) tính giá trị số.
2. Dùng toán tử gán (`=`, `+=`, `-=`, ...) cập nhật biến.
3. Dùng toán tử so sánh (`==`, `!=`, `<`, `>`, `<=`, `>=`) trả về `true`/`false`.
4. Dùng toán tử logic (`&&`, `||`, `!`) kết hợp điều kiện.
5. Dự đoán thứ tự thực hiện của các toán tử trong một biểu thức.

# Giải thích

Bài 004 đã viết chương trình tính toán đơn giản với biến, kiểu và `final`. Bài này đi sâu vào **toán tử** — các ký hiệu thực hiện phép tính trên biến và giá trị.

## 1. Toán tử số học

`+ - * /` là cộng, trừ, nhân, chia. `%` là chia lấy dư (lấy số dư sau khi chia).

```java
int a = 10;
int b = 3;
System.out.println(a + b);   // 13
System.out.println(a - b);   // 7
System.out.println(a * b);   // 30
System.out.println(a / b);   // 3 (chia nguyên, lấy phần nguyên)
System.out.println(a % b);   // 1 (dư của 10 chia 3)
```

**Lý do:** `a / b` với hai `int` lấy phần nguyên (3, không phải 3.33…); `a % b` cho dư 1.

## 2. Toán tử gán

`=` gán giá trị cho biến. Các dạng rút gọn: `x += 1` bằng `x = x + 1`; tương tự `-=`, `*=`, `/=`, `%=`.

```java
int score = 0;
score += 5;   // score thành 5
score *= 2;   // score thành 10
```

## 3. Toán tử so sánh

So sánh hai giá trị, kết quả là `boolean` (`true` hoặc `false`): `==`, `!=`, `<`, `>`, `<=`, `>=`.

```java
int x = 7;
int y = 10;
System.out.println(x < y);   // true
System.out.println(x == y);  // false
```

**Quan trọng:** `==` là so sánh (hai dấu bằng), khác `=` là gán (một dấu bằng).

## 4. Toán tử logic

`&&` (và), `||` (hoặc), `!` (phủ định) kết hợp các điều kiện `boolean`.

```java
boolean hasTicket = true;
boolean isMember = false;
System.out.println(hasTicket && isMember);  // false
System.out.println(hasTicket || isMember);  // true
System.out.println(!isMember);              // true
```

## 5. Thứ tự thực hiện

`*` `/` `%` thực hiện trước `+` `-`. Dùng ngoặc `()` nếu muốn thay đổi thứ tự.

```java
System.out.println(10 + 2 * 3);   // 16 (nhân trước)
System.out.println((10 + 2) * 3); // 36 (ngoặc trước)
```

# Ví dụ

## I Do — ví dụ mẫu: tính tiền giảm giá

```java
public class DiscountCalc {
    public static void main(String[] args) {
        int price = 100000;
        int discountPercent = 20;
        int discount = price * discountPercent / 100;
        int finalPrice = price - discount;
        System.out.println("Gia giam: " + discount);
        System.out.println("Gia sau giam: " + finalPrice);
    }
}
```

**Lý do từng bước:**

- `price * discountPercent / 100` tính số tiền giảm (nhân trước, chia sau).
- `price - discount` tính giá sau giảm.
- `+` giữa chuỗi và số ghép chúng thành văn bản (xem bài 004).

Dịch và chạy:

```
javac DiscountCalc.java
java DiscountCalc
```

Kết quả:

```
Gia giam: 20000
Gia sau giam: 80000
```

## We Do — cùng làm: tính chia lấy dư

Tôi bắt đầu chương trình tính số dư, để chỗ trống cho bạn điền:

```java
public class Remainder {
    public static void main(String[] args) {
        int minutes = 125;
        int hours = minutes / 60;   // đã điền
        int leftover = ____;        // BẠN ĐIỀN: số phút còn lại sau khi chia cho 60
        System.out.println(hours + " gio " + leftover + " phut");
    }
}
```

**Gợi ý:** dùng toán tử `%` để lấy dư.

Đáp án:

```java
        int leftover = minutes % 60;
```

Kết quả khi chạy:

```
2 gio 5 phut
```

**Kiểm tra trước khi tự làm:** Bạn đã biết `%` lấy số dư sau khi chia? Nếu chưa, xem lại phần We Do.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `Average.java`: tính trung bình cộng của 3 số `int` (dùng `double` cho kết quả).
2. `IsEven.java`: kiểm tra một số chẵn hay lẻ bằng `%` (in `true`/`false`).
3. `CanVote.java`: kiểm tra `age >= 18` (in `true`/`false`).
4. `CanEnter.java`: kiểm tra `hasTicket && isMember` (in `true`/`false`).

# Lỗi hay gặp

- **Nhầm `=` với `==`.**
  - Sai: `if (x = 5) {...}`.
  - Thông báo lỗi thực: `error: incompatible types: int cannot be converted to boolean`.
  - Vì sao: `=` gán giá trị (kết quả là `int`), nhưng `if` cần điều kiện `boolean`; `==` mới so sánh.
  - Sửa: `if (x == 5) {...}`.

- **Chia lấy phần nguyên khi muốn số thực.**
  - Sai: `double avg = (7 + 8 + 9) / 3;` (kết quả `8.0`, không phải `8.0`… chính xác là `8.0` nhưng với số lẻ sẽ sai).
  - Thông báo lỗi thực: không có lỗi trình biên dịch; lỗi sai logic (kết quả bị làm tròn).
  - Vì sao: chia hai `int` lấy phần nguyên.
  - Sửa: dùng toán hạng `double` (ví dụ `(7.0 + 8.0 + 9.0) / 3`).

- **Sai thứ tự toán tử.**
  - Sai: `10 + 2 * 3` hy vọng ra `36`.
  - Thông báo lỗi thực: không có lỗi; kết quả `16` (không phải `36`).
  - Vì sao: `*` thực hiện trước `+`.
  - Sửa: `(10 + 2) * 3` nếu muốn `36`.

- **Quen `!` trước điều kiện.**
  - Sai: `!hasTicket == true` (khó đọc, dễ hiểu lầm).
  - Thông báo lỗi thực: không có lỗi; nhưng dễ hiểu ngược.
  - Vì sao: `!` phủ định, kết hợp với `==` dễ gây nhầm lẫn.
  - Sửa: viết rõ `hasTicket == false` hoặc `!hasTicket`.

# Tóm tắt

- Toán tử số học: `+ - * / %`; `%` lấy dư.
- Toán tử gán: `=` và các dạng rút gọn `+=`, `-=`, …
- Toán tử so sánh: `== != < > <= >=` trả về `boolean`.
- Toán tử logic: `&& || !` kết hợp điều kiện.
- `*` `/` `%` trước `+` `-`; dùng ngoặc `()` để thay đổi thứ tự.
- `=` gán, `==` so sánh — không được lẫn nhau.

Bài kế tiếp: `006-strings` — xử lý chuỗi: nối, cắt, so sánh, định dạng.
