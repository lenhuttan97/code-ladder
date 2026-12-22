---
title: "Vòng lặp"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/007-conditionals
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, loops
  - https://thinkjava.org/  # Think Java 2e, ch. 6 Loops and Strings (pp. 89–104)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 3.1/3.3/3.4 loops (pp. 75–102)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết vòng lặp `for` để lặp số lần biết trước.
2. Viết vòng lặp `for-each` để duyệt từng phần tử của mảng.
3. Viết vòng lặp `while` khi không biết trước số lần lặp.
4. Viết vòng lặp `do-while` khi cần chạy ít nhất một lần.
5. Dùng `break` và `continue` để điều khiển vòng lặp.

# Giải thích

Bài 007 đã học rẽ nhánh. Bài này chuyển đến **vòng lặp** — chương trình thực hiện một khối lệnh nhiều lần.

## 1. Vòng lặp `for`

Dùng khi biết trước số lần lặp.

```java
for (int i = 1; i <= 5; i++) {
    System.out.println("Lần " + i);
}
```

**Lý do từng phần:**

- `int i = 1` khởi tạo biến đếm.
- `i <= 5` điều kiện tiếp tục lặp; sai thì dừng.
- `i++` tăng biến đếm sau mỗi lần.

Kết quả:

```
Lần 1
Lần 2
Lần 3
Lần 4
Lần 5
```

## 2. Vòng lặp `for-each`

**Mảng** là một dãy giá trị cùng kiểu, viết trong `{...}`; bài 009 học kỹ. `for-each` duyệt từng phần tử của mảng, không cần biến chỉ số. Nó không dùng trực tiếp được với `String`.

```java
String[] names = {"An", "Bình", "Châu"};
for (String name : names) {
    System.out.println("Xin chào, " + name);
}
```

**Lý do:** `String name : names` nghĩa là lấy từng phần tử của `names` gán cho `name`, chạy hết mảng.

Kết quả:

```
Xin chào, An
Xin chào, Bình
Xin chào, Châu
```

## 3. Vòng lặp `while`

Dùng khi không biết trước số lần lặp, chỉ biết điều kiện dừng.

```java
int i = 1;
while (i <= 3) {
    System.out.println("Đang lặp lần " + i);
    i++;
}
```

**Lý do:** biến đếm phải tăng thủ công bên trong; quên tăng sẽ lặp vĩnh viễn.

Kết quả:

```
Đang lặp lần 1
Đang lặp lần 2
Đang lặp lần 3
```

## 4. Vòng lặp `do-while`

Tương tự `while`, nhưng kiểm tra điều kiện ở cuối, nên chạy ít nhất một lần.

```java
int i = 1;
do {
    System.out.println("Chạy ít nhất một lần");
    i++;
} while (i <= 1);
```

Kết quả:

```
Chạy ít nhất một lần
```

## 5. `break` và `continue`

- `break`: thoát ngay khỏi vòng lặp.
- `continue`: bỏ qua phần còn lại của lần lặp hiện tại, sang lần tiếp theo.

```java
for (int i = 1; i <= 5; i++) {
    if (i == 3) {
        continue;   // bỏ qua lần 3
    }
    System.out.println("i = " + i);
    if (i == 4) {
        break;      // thoát ở lần 4
    }
}
```

Kết quả:

```
i = 1
i = 2
i = 4
```

# Ví dụ

## I Do — ví dụ mẫu: tính tổng từ 1 đến n

```java
public class SumLoop {
    public static void main(String[] args) {
        int n = 5;
        int sum = 0;
        for (int i = 1; i <= n; i++) {
            sum = sum + i;
        }
        System.out.println("Tổng từ 1 đến " + n + " là " + sum);
    }
}
```

**Lý do từng bước:**

- `sum = 0` khởi tạo tổng.
- Mỗi lần lặp cộng `i` vào `sum`.
- Sau khi lặp xong, in tổng.

Dịch và chạy:

```
javac SumLoop.java
java SumLoop
```

Kết quả:

```
Tổng từ 1 đến 5 là 15
```

## We Do — cùng làm: đếm ngược

In 5, 4, 3, 2, 1 mỗi số một dòng, rồi in `Kết thúc!`. Gợi ý: `for` có ba phần là khởi tạo, điều kiện để **còn lặp**, và cập nhật. Lần này biến đếm giảm dần.

Chép khung dưới đây vào `Countdown.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
public class Countdown {
    public static void main(String[] args) {
        for (int i = ____; ____; ____) {
            System.out.println(i);
        }
        System.out.println("Kết thúc!");
    }
}
```

Đáp án (`code/Countdown.java`):

```java
public class Countdown {
    public static void main(String[] args) {
        for (int i = 5; i >= 1; i--) {
            System.out.println(i);
        }
        System.out.println("Kết thúc!");
    }
}
```

Kết quả:

```
5
4
3
2
1
Kết thúc!
```

Hai lỗi dễ gặp ở đây: viết `i > 1` thì thiếu số 1; viết `i++` thì `i` tăng mãi và điều kiện `i >= 1` luôn đúng.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `TimesTable.java`: in bảng nhân 5 (từ 5×1 đến 5×10).
2. `Factorial.java`: tính giai thừa của 5 (`1×2×3×4×5 = 120`).
3. `EvenSum.java`: tính tổng các số chẵn từ 2 đến 10.
4. `BreakDemo.java`: in từ 1 đến 10, dừng khi gặp 7 (dùng `break`).

# Lỗi hay gặp

- **Quên tăng biến đếm trong `while`.**
  - Sai: `while (i <= 3) { System.out.println(i); }` (không có `i++`; xem `InfiniteWhile.java`, dừng bằng Ctrl+C).
  - Thông báo lỗi thực: không có lỗi trình biên dịch; chương trình lặp vĩnh viễn (in liên tục).
  - Vì sao: điều kiện `i <= 3` luôn đúng.
  - Sửa: thêm `i++;` trong vòng lặp.

- **Sai điều kiện dừng trong `for`.**
  - Sai: `for (int i = 1; i < 5; i++)` hy vọng in 5 lần nhưng chỉ in 4 lần (1,2,3,4).
  - Thông báo lỗi thực: không có lỗi; kết quả thiếu một lần.
  - Vì sao: `i < 5` dừng khi `i` bằng 5.
  - Sửa: `i <= 5` nếu muốn in đến 5.

- **Sai kiểu biến trong `for-each`.**
  - Sai: gán phần tử vào biến sai kiểu (ví dụ `int name : numbers` với mảng `String`).
  - Thông báo lỗi thực: `error: incompatible types: String cannot be converted to int`.
  - Vì sao: kiểu biến phải khớp kiểu phần tử mảng.
  - Sửa: `String name : numbers`.

- **Vòng lặp vĩnh viễn với `do-while`.**
  - Sai: điều kiện sau `while` luôn `true`.
  - Thông báo lỗi thực: không có lỗi trình biên dịch; chương trình không dừng.
  - Vì sao: `do-while` luôn chạy ít nhất một lần và tiếp tục nếu điều kiện đúng.
  - Sửa: viết điều kiện có thể sai được.

# Tóm tắt

- `for`: biết trước số lần lặp.
- `for-each`: duyệt từng phần tử của mảng.
- `while`: không biết trước số lần, kiểm tra điều kiện ở đầu.
- `do-while`: chạy ít nhất một lần, kiểm tra điều kiện ở cuối.
- `break` thoát vòng lặp; `continue` bỏ qua lần hiện tại.

Bài kế tiếp: `009-arrays` — khai báo, duyệt, sắp xếp và sao chép mảng.
