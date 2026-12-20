---
title: "Rẽ nhánh"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/006-strings
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, conditionals
  - https://thinkjava.org/  # Think Java 2e, ch. 5 Conditionals and Logic (pp. 71–85)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 3.3/3.5 if and switch (pp. 91–108)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lệnh `if/else` để chọn một trong hai nhánh.
2. Viết nhiều nhánh bằng `if/else if/else`.
3. Dùng `switch-case` để chọn nhiều trường hợp có cùng một biến.
4. Điều khiển luồng chạy chương trình bằng điều kiện `boolean`.

# Giải thích

Bài 006 đã học chuỗi. Bài này chuyển đến **rẽ nhánh** — chương trình chọn đường đi khác nhau theo điều kiện.

## 1. Lệnh `if/else`

`if` kiểm tra điều kiện `boolean`; nếu đúng thì chạy nhánh `if`, nếu sai thì chạy nhánh `else`.

```java
int score = 85;
if (score >= 80) {
    System.out.println("Đạt");
} else {
    System.out.println("Chưa đạt");
}
```

**Lý do:** `score >= 80` là `true` (85 ≥ 80), nên in "Đạt".

## 2. Nhiều nhánh `if/else if/else`

Khi có hơn hai trường hợp, thêm `else if` giữa `if` và `else`.

```java
int score = 72;
if (score >= 80) {
    System.out.println("Đạt");
} else if (score >= 50) {
    System.out.println("Trung bình");
} else {
    System.out.println("Chưa đạt");
}
```

Java chạy nhánh đầu tiên có điều kiện `true`, bỏ qua các nhánh còn lại.

## 3. `switch-case`

`switch` chọn nhanh theo giá trị của một biến. Mỗi `case` cần `break` để không tiếp tục chạy vào các `case` sau (tràn nhánh).

```java
int day = 3;
switch (day) {
    case 1:
        System.out.println("Thứ hai");
        break;
    case 2:
        System.out.println("Thứ ba");
        break;
    case 3:
        System.out.println("Thứ tư");
        break;
    default:
        System.out.println("Không xác định");
        break;
}
```

**Quan trọng:** Quên `break` sẽ làm chương trình chạy tiếp các `case` kế tiếp (tràn nhánh).

# Ví dụ

## I Do — ví dụ mẫu: xếp loại học lực

```java
public class Grade {
    public static void main(String[] args) {
        int score = 72;
        if (score >= 80) {
            System.out.println("Xếp loại: Đạt");
        } else if (score >= 50) {
            System.out.println("Xếp loại: Trung bình");
        } else {
            System.out.println("Xếp loại: Chưa đạt");
        }
    }
}
```

**Lý do từng bước:**

- `score >= 80` sai (72 < 80), bỏ qua nhánh đầu.
- `score >= 50` đúng (72 ≥ 50), chạy nhánh `else if`, in "Xếp loại: Trung bình".
- Bỏ qua nhánh `else` cuối cùng.

Dịch và chạy:

```
javac Grade.java
java Grade
```

Kết quả:

```
Xếp loại: Trung bình
```

## We Do — cùng làm: kiểm tra số lẻ chẵn

Tôi bắt đầu chương trình kiểm tra số lẻ chẵn, để chỗ trống cho bạn điền:

```java
public class OddEven {
    public static void main(String[] args) {
        int number = 7;
        if (____) {   // BẠN ĐIỀN: điều kiện số chẵn (number % 2 == 0)
            System.out.println("Chẵn");
        } else {
            System.out.println("Lẻ");
        }
    }
}
```

**Gợi ý:** số chẵn nếu chia hết cho 2, dùng `number % 2 == 0`.

Đáp án:

```java
        if (number % 2 == 0) {
```

Kết quả khi chạy:

```
Lẻ
```

**Kiểm tra trước khi tự làm:** Bạn đã biết điều kiện trong `if` phải là `boolean`? Nếu chưa, xem lại phần We Do.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `CanVote.java`: nếu `age >= 18` in "Đủ tuổi", ngược lại in "Chưa đủ tuổi".
2. `GradeSwitch.java`: dùng `switch` in tên thứ theo số (1 = Thứ hai, 2 = Thứ ba, …).
3. `Max.java`: tìm số lớn hơn trong hai số, in kết quả.
4. `Ticket.java`: nếu `hasTicket && isMember` in "Được vào", ngược lại in "Không được vào".

# Lỗi hay gặp

- **Gán thay vì so sánh trong `if`.**
  - Sai: `if (x = 5) {...}`.
  - Thông báo lỗi thực: `error: incompatible types: int cannot be converted to boolean`.
  - Vì sao: `=` gán (kết quả `int`), `if` cần `boolean`; `==` mới so sánh.
  - Sửa: `if (x == 5) {...}`.

- **Quên `break` ở `switch`.**
  - Sai: `case 3:` không có `break`, tiếp tục chạy `case 4`.
  - Thông báo lỗi thực: không có lỗi trình biên chuẩn; kết quả sai (chạy nhiều `case`).
  - Vì sao: không có `break` thì Java chạy tiếp các `case` sau (tràn nhánh).
  - Sửa: thêm `break` cuối mỗi `case`.

- **Thiếu nhánh `else`.**
  - Sai: chỉ có `if` không có `else`, nếu điều kiện sai chương trình không in gì.
  - Thông báo lỗi thực: không có lỗi; nhưng có thể thiếu kết quả mong muốn.
  - Vì sao: `if` không bắt buộc phải có `else`, nhưng bạn cần rõ ràng muốn làm gì khi sai.
  - Sửa: thêm `else` nếu cần xử lý trường hợp sai.

- **So sánh chuỗi bằng `==` trong `if`.**
  - Sai: `if (name == "An") {...}`.
  - Thông báo lỗi thực: không có lỗi trình biên chuẩn; nhưng kết quả không đáng tin cậy (so sánh vùng nhớ).
  - Vì sao: `==` so sánh vùng nhớ, không phải chuỗi.
  - Sửa: `if (name.equals("An")) {...}`.

# Tóm tắt

- `if/else` chọn một trong hai nhánh theo điều kiện `boolean`.
- `if/else if/else` chọn nhiều nhánh, chạy nhánh đầu tiên có điều kiện `true`.
- `switch-case` chọn theo giá trị biến, mỗi `case` cần `break` để tránh chạy tiếp.
- Điều kiện trong `if` phải là `boolean`; so sánh chuỗi dùng `equals`.

Bài kế tiếp: `008-vòng-lặp` — `for`, `while`, `do-while`.
