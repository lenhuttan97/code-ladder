---
title: "Mini-project: chương trình tính toán đơn giản"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/000-what-is-java
  - tracks/java/core/L0-beginner/001-jdk-setup
  - tracks/java/core/L0-beginner/002-hello-world
  - tracks/java/core/L0-beginner/003-variables-and-types
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, variables and operators
  - https://thinkjava.org/  # Think Java 2e, ch. 2 Variables and Operators (pp. 17–32)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.2 Variables and the Primitive Types (pp. 23–28)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dùng JDK (`javac`, `java`) để viết, dịch và chạy một chương trình console hoàn chỉnh.
2. Dùng biến, kiểu dữ liệu, phép toán số và `final` để xây chương trình tính toán.
3. Hiển thị kết quả tính toán theo định dạng dễ đọc.

# Giải thích

Bài 003 đã học biến, kiểu dữ liệu, `final` và phép toán. Bài này áp dụng tất cả vào một **chương trình thực tế**: tính hóa đơn mua hàng (tiền hàng, thuế VAT, tiền trả). Đây là bước đầu tiên từ "một lệnh" sang "một chương trình có nhiều bước".

## 1. Xây hóa đơn: bước đầu

Chương trình tính tổng tiền hai mặt hàng, thuế VAT 8% và tiền phải trả.

```java
public class Invoice {
    public static void main(String[] args) {
        final double VAT = 0.08;
        double bookPrice = 120000;
        double penPrice = 15000;
        double total = bookPrice + penPrice;
        double tax = total * VAT;
        double amountDue = total + tax;
        System.out.println("Tiền sách: " + bookPrice);
        System.out.println("Tiền bút: " + penPrice);
        System.out.println("Tổng tiền hàng: " + total);
        System.out.println("Thuế VAT: " + tax);
        System.out.println("Tiền phải trả: " + amountDue);
    }
}
```

**Lý do từng bước:**

- `final double VAT = 0.08;` — thuế không đổi trong chương trình, dùng `final`.
- `bookPrice`, `penPrice` — giá tiền, kiểu `double` (có phần thập phân).
- `total = bookPrice + penPrice` — phép cộng.
- `tax = total * VAT` — phép nhân.
- `amountDue = total + tax` — tổng cuối cùng.
- Mỗi `System.out.println` in một thông tin.
- Nối chuỗi với số: dấu `+` giữa một chuỗi (`"Tiền sách: "`) và một số (`bookPrice`) ghép chúng thành một chuỗi văn bản, ví dụ với `double bookPrice = 120000;` thì `"Tiền sách: " + bookPrice` thành `"Tiền sách: 120000.0"`. Đây là cách Java tạo thông điệp xuất ra màn hình.

Kết quả:

```
Tiền sách: 120000.0
Tiền bút: 15000.0
Tổng tiền hàng: 135000.0
Thuế VAT: 10800.0
Tiền phải trả: 145800.0
```

**Vì sao quan trọng?** Một chương trình thực tế là nhiều bước gom nhau, mọi bước dùng kết quả của bước trước. Việc đặt tên biến dễ hiểu (`bookPrice`, `amountDue`) giúp người đọc biết chương trình làm gì.

## 2. Thứ tự phép toán

`*` và `/` thực hiện trước `+` và `-`. Muốn tính theo thứ tự khác, dùng ngoặc.

Ví dụ: `(bookPrice + penPrice) * VAT` tính tổng trước, mới nhân thuế. Không ngoặc: `bookPrice + penPrice * VAT` nhân `penPrice` với `VAT` trước — kết quả sai.

# Ví dụ

## I Do — ví dụ mẫu: hóa đơn

Tôi tạo file `Invoice.java` chứa chương trình tính hóa đơn:

```java
public class Invoice {
    public static void main(String[] args) {
        final double VAT = 0.08;
        double bookPrice = 120000;
        double penPrice = 15000;
        double total = bookPrice + penPrice;
        double tax = total * VAT;
        double amountDue = total + tax;
        System.out.println("Tiền sách: " + bookPrice);
        System.out.println("Tiền bút: " + penPrice);
        System.out.println("Tổng tiền hàng: " + total);
        System.out.println("Thuế VAT: " + tax);
        System.out.println("Tiền phải trả: " + amountDue);
    }
}
```

**Lý do từng bước:**

- `final double VAT = 0.08;` — thuế không đổi trong chương trình, dùng `final`.
- `bookPrice`, `penPrice` — giá tiền, kiểu `double` (có phần thập phân).
- `total = bookPrice + penPrice` — phép cộng.
- `tax = total * VAT` — phép nhân.
- `amountDue = total + tax` — tổng cuối cùng.
- Mỗi `System.out.println` in một thông tin.
- Dấu `+` giữa chuỗi và số ghép chúng thành văn bản (xem phần Giải thích trên).

Dịch và chạy:

```
javac Invoice.java
java Invoice
```

Kết quả:

```
Tiền sách: 120000.0
Tiền bút: 15000.0
Tổng tiền hàng: 135000.0
Thuế VAT: 10800.0
Tiền phải trả: 145800.0
```

## We Do — cùng làm: thêm mặt hàng giấy

Tôi bắt đầu chương trình thêm mặt hàng `paperPrice`, để chỗ trống cho bạn điền:

```java
public class Invoice2 {
    public static void main(String[] args) {
        final double VAT = 0.08;
        double bookPrice = 120000;
        double penPrice = 15000;
        double paperPrice = ____;   // BẠN ĐIỀN: giá giấy (ví dụ 30000)
        double total = ____;        // BẠN ĐIỀN: tổng ba mặt hàng
        double tax = total * VAT;
        double amountDue = total + tax;
        System.out.println("Tổng tiền hàng: " + total);
        System.out.println("Tiền phải trả: " + amountDue);
    }
}
```

**Gợi ý:** `total = bookPrice + penPrice + paperPrice;`.

Đáp án:

```java
        double paperPrice = 30000;
        double total = bookPrice + penPrice + paperPrice;
```

Kết quả (với paperPrice 30000):

```
Tổng tiền hàng: 165000.0
Tiền phải trả: 178200.0
```

**Kiểm tra trước khi tự làm:** Bạn đã biết sao cần `final` cho VAT và sao `*` thực hiện trước `+`? Nếu chưa, xem lại phần 1-2.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `CircleArea.java`: bán kính `r = 7`, in chu vi `2 * 3.14 * r` và diện tích `3.14 * r * r`.
2. `Salary.java`: `baseSalary = 5000000`, `bonus = 500000`, in tổng lương.
3. `Discount.java`: `price = 100000`, `discount = 0.2`, in `price * (1 - discount)` (giá sau giảm).
4. `Average.java`: in trung bình của 10, 20, 30.

# Lỗi hay gặp

- **Sai thứ tự phép toán.**
  - Sai: `bookPrice + penPrice * VAT` (nhân `penPrice` với `VAT` trước).
  - Thông báo: không có lỗi trình biên dịch, lỗi sai logic (kết quả thuế sai).
  - Vì sao: `*` thực hiện trước `+`.
  - Sửa: dùng ngoặc `(bookPrice + penPrice) * VAT`.

- **Tên biến không đặt dễ hiểu.**
  - Sai: `double a = 120000; double b = 15000;`.
  - Thông báo: không có lỗi, nhưng không biết `a`, `b` là gì.
  - Vì sao: tên `a`, `b` không nói nghĩa.
  - Sửa: đặt tên `bookPrice`, `penPrice`.

- **Quên `final` cho hằng số.**
  - Sai: `double VAT = 0.08;` sau đó `VAT = 0.1;` nhầm.
  - Thông báo: không có lỗi, nhưng thuế bị đổi nhầm.
  - Vì sao: không có `final` thì biến có thể bị thay đổi.
  - Sửa: `final double VAT = 0.08;`.

- **Chia lấy phần nguyên không ở dạng.**
  - Sai: `double average = (10 + 20 + 30) / 3;` với toàn toán hạng int — ở đây kết quả `20` đúng, nhưng nếu đổi số lẻ có thể bị sai.
  - Vì sao: chia int lấy phần nguyên.
  - Sửa: dùng `double` cho toán hạng (ví dụ `10.0`).

# Tóm tắt

- Chương trình console = lớp có `main`, nhiều bước tính toán liên lap.
- Dùng `final` cho hằng số (VAT, pi…); `double` cho tiền và số thực.
- `*`/`/` thực hiện trước `+`/`-`; dùng ngoặc nếu cần thứ tự khác.
- Tên biến đặt dễ hiểu giúp người đọc (và bạn sau này) hiểu chương trình.

Đây là bài cuối khoá L0 java/core. Bài kế tiếp (`005-operators`) học toán tử số học, gán, so sánh và logic.
