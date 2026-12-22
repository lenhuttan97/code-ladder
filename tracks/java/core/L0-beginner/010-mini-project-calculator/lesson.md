---
title: "Mini-project: máy tính console"
track: java/core
level: L0
prereqs:
  - tracks/java/core/L0-beginner/005-operators
  - tracks/java/core/L0-beginner/006-strings
  - tracks/java/core/L0-beginner/007-conditionals
  - tracks/java/core/L0-beginner/008-loops
  - tracks/java/core/L0-beginner/009-arrays
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/the-java-handbook/  # freeCodeCamp The Java Handbook, operators, strings, conditionals
  - https://thinkjava.org/  # Think Java 2e, ch. 2 Variables and Operators (pp. 17–32), ch. 5 Conditionals and Logic (pp. 71–85)
  - https://math.hws.edu/javanotes/  # Introduction to Programming Using Java 9e, ch. 2.4 Text Input and Output (pp. 38–46)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chạy một chương trình console đọc nhập từ bàn phím hoặc qua ống `|`.
2. Viết chương trình dùng `Scanner`, `split`, `switch`, vòng lặp và mảng.
3. Sửa lỗi chia cho 0, phép toán không hỗ trợ và thiếu giá trị (chỉ dùng `if`, chưa dùng `try/catch`).
4. Chọn câu lệnh đúng để thoát vòng lặp (`break`) và so sánh chuỗi (`equals`).

# Giải thích

Bài 005–009 đã học toán tử, chuỗi, rẽ nhánh, vòng lặp và mảng. Bài này áp dụng tất cả vào một **máy tính console** đọc nhập từ người dùng.

## Bước 1: Đọc một dòng nhập (Scanner, nextLine)

`Scanner` là lớp trong gói `java.util` dùng để đọc dữ liệu từ nguồn vào. `new Scanner(System.in)` tạo scanner đọc từ bàn phím (hoặc dữ liệu được truyền vào qua ống `|`). `sc.nextLine()` đọc toàn bộ một dòng nhập thành một chuỗi `String`.

```java
Scanner sc = new Scanner(System.in);
String line = sc.nextLine();
```

Người dùng nhập `5 + 3` thì `line` nhận chuỗi `"5 + 3"`. Ý mới ở đây là `Scanner(System.in)` và `nextLine()`.

## Bước 2: Tách dòng thành 3 phần (split, parseDouble)

`split` là phương thức mới của `String`: `line.split(" ")` cắt chuỗi ở mỗi dấu cách và trả về một mảng. `"5 + 3"` thành mảng `{"5", "+", "3"}`. `Double.parseDouble("5")` chuyển chuỗi thành số thực.

```java
String[] tokens = line.split(" ");
double a = Double.parseDouble(tokens[0]);
String operator = tokens[1];
double b = Double.parseDouble(tokens[2]);
```

Phải đảm bảo `tokens.length >= 3`, không thì nhập thiếu hoặc sai định dạng.

## Bước 3: Chọn phép toán (switch, bài 007)

`switch (operator)` chọn nhánh theo giá trị chuỗi. `default` xử lý phép toán không hỗ trợ. Chia cho 0 phải kiểm tra `b == 0` trước khi chia.

## Bước 4: Lặp và thoát (while, break)

`while (true)` lặp mãi cho đến khi gặp `break`. Thoát khi nhập `"q"`. So sánh chuỗi dùng `line.equals("q")`, không dùng `==` (bài 006).

Lịch sử lưu vào `double[] history` kích thước 5 (bài 009), ngừng lưu khi mảng đầy.

# Ví dụ

## I Do — ví dụ mẫu: máy tính đầy đủ

```java
import java.util.Scanner;
import java.util.Arrays;

public class Calculator {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double[] history = new double[5];
        int saved = 0;
        int count = 0;
        while (true) {
            System.out.print("Nhập phép tính (vd 5 + 3) hoặc q để thoát: ");
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            String[] tokens = line.split(" ");
            if (tokens.length < 3) {
                System.out.println("Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)");
                continue;
            }
            double a = Double.parseDouble(tokens[0]);
            String operator = tokens[1];
            double b = Double.parseDouble(tokens[2]);
            double result = 0;
            boolean ok = true;
            switch (operator) {
                case "+": result = a + b; break;
                case "-": result = a - b; break;
                case "*": result = a * b; break;
                case "/":
                    if (b == 0) {
                        System.out.println("Lỗi: chia cho 0");
                        ok = false;
                    } else {
                        result = a / b;
                    }
                    break;
                case "%":
                    if (b == 0) {
                        System.out.println("Lỗi: chia cho 0");
                        ok = false;
                    } else {
                        result = a % b;
                    }
                    break;
                default:
                    System.out.println("Lỗi: phép toán không hỗ trợ");
                    ok = false;
                    break;
            }
            if (!ok) {
                continue;
            }
            System.out.println("Kết quả: " + result);
            count++;
            if (saved < 5) {
                history[saved] = result;
                saved++;
            }
        }
        System.out.println("Lịch sử: " + Arrays.toString(Arrays.copyOf(history, saved)));
        System.out.println("Số phép tính đã thực hiện: " + count);
        sc.close();
    }
}
```

**Lý do từng bước:**

- `while (true)` lặp liên tục cho đến khi gặp `break`.
- Đọc từng dòng bằng `nextLine`, tách thành 3 phần: số, phép toán, số (`split` cắt chuỗi, `parseDouble` đổi chuỗi thành số).
- `switch` chọn phép toán; `default` và `chia cho 0` xử lý riêng rồi `continue` sang lượt tiếp theo.
- `count++` đếm phép tính thành công; `history` lưu tối đa 5 kết quả.
- Sau `q`, in mảng lịch sử (chỉ phần đã lưu) và tổng số phép tính.

Chạy với nhập được truyền vào qua ống `|`:

```
printf '5 + 3\nq\n' | java Calculator
```

Kết quả:

```
Nhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 8.0
Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: [8.0]
Số phép tính đã thực hiện: 1
```

Lưu ý: mỗi lần chạy cần có dòng `q` cuối cùng để thoát; nếu không, chương trình sẽ cố đọc thêm dòng và ném `NoSuchElementException`.

## We Do — cùng làm: cộng dồn đến khi gõ `q`

Một chương trình nhỏ hơn máy tính nhưng dùng cùng bộ khung: đọc từng số, cộng dồn, gõ `q` thì dừng và in tổng. Gợi ý: xem lại bước 1, 2 và 4; dữ liệu đọc vào luôn là chuỗi.

Chép khung dưới đây vào `AddLoop.java` trong một thư mục riêng, điền các chỗ `____`, rồi dịch và chạy.

```java
import java.util.Scanner;

public class AddLoop {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double sum = 0;
        while (____) {
            System.out.print("Nhập số hoặc q để thoát: ");
            String line = sc.nextLine();
            if (____) {
                ____;
            }
            sum = sum + ____;
        }
        System.out.println("Tổng: " + sum);
        sc.close();
    }
}
```

Đáp án (`code/AddLoop.java`):

```java
import java.util.Scanner;

public class AddLoop {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        double sum = 0;
        while (true) {
            System.out.print("Nhập số hoặc q để thoát: ");
            String line = sc.nextLine();
            if (line.equals("q")) {
                break;
            }
            sum = sum + Double.parseDouble(line);
        }
        System.out.println("Tổng: " + sum);
        sc.close();
    }
}
```

Kết quả khi chạy `printf '10\n2.5\nq\n' | java AddLoop`:

```
Nhập số hoặc q để thoát: Nhập số hoặc q để thoát: Nhập số hoặc q để thoát: Tổng: 12.5
```

Phải kiểm tra `q` **trước** khi đổi sang số. Đảo thứ tự thì `Double.parseDouble("q")` ném `NumberFormatException`.

## You Do — tự làm (giải pháp trong `code/`, chạy bằng `run.sh`)

1. `PowerCalculator.java`: thêm phép lũy thừa `^` dùng vòng lặp `for` (bài 005, 008). Đọc nhập như `Calculator`.
2. `HistoryAverage.java`: tính trung bình của mảng lịch sử và in ra sau khi nhập `q` (bài 009).
3. `TokenCount.java`: từ chối nhập nếu ít hơn 3 giá trị, sau đó in số dòng bị từ chối (bước 2).
4. `ErrorCount.java`: đếm số dòng lỗi (thiếu token, chia cho 0, phép toán không hỗ trợ) và in tổng kết (bài 005, 007, 009).

# Lỗi hay gặp

- **Đọc sai kiểu dữ liệu.**
  - Sai: `double operator = sc.nextDouble();` khi nhập `"+"` (xem `BrokenCalculator.java`).
  - Thông báo lỗi thực: `Exception in thread "main" java.util.InputMismatchException`.
  - Vì sao: `"+"` không phải số, `nextDouble` không đọc được.
  - Sửa: đọc phép toán dưới dạng chuỗi (`tokens[1]` từ `split`, hoặc `sc.next()`).

- **So sánh chuỗi bằng `==` thay cho `equals`.**
  - Sai: `if (line == "q")` (xem `BrokenEquals.java`).
  - Thông báo lỗi thực: `Exception in thread "main" java.util.NoSuchElementException: No line found`. Vì `line == "q"` luôn `false` (chuỗi đọc được và hằng `"q"` là hai đối tượng khác nhau), vòng lặp không bao giờ gặp `break`, nên tiếp tục đọc cho đến khi input hết thì ném ngoại lệ này. (Lưu ý: hằng chuỗi đôi khi so sánh bằng `==` đúng vì trùng đối tượng nội bộ, nhưng không nên dựa vào điều này.)
  - Vì sao: `==` so sánh tham chiếu đối tượng; `equals` so sánh nội dung chuỗi (bài 006).
  - Sửa: `if (line.equals("q"))`.

- **Lưu lịch sử quá kích thước mảng.**
  - Sai: `history[saved] = result;` khi `saved` đã bằng 5 (xem `BrokenHistory.java`).
  - Thông báo lỗi thực: `Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5`.
  - Vì sao: chỉ số hợp lệ là 0–4; `saved` thành 5 thì chỉ số 5 vượt mảng.
  - Sửa: chỉ lưu khi `saved < 5`.

- **Thiếu `break` trong `switch`.**
  - Sai: `case "+":` không có `break`, rơi sang nhánh sau (xem `BrokenSwitch.java`).
  - Thông báo lỗi thực: không ném ngoại lệ, nhưng kết quả sai: nhập `5 + 3` in `Kết quả: 5.0` thay vì `8.0`.
  - Vì sao: không có `break` thì Java chạy tiếp các nhánh sau (tràn nhánh).
  - Sửa: thêm `break` cuối mỗi `case`.

- **Nhập chữ thay cho số.**
  - Sai: `Double.parseDouble(tokens[0])` khi `tokens[0]` là `"abc"` (xem `BrokenParse.java`).
  - Thông báo lỗi thực: `Exception in thread "main" java.lang.NumberFormatException: For input string: "abc"`.
  - Vì sao: `"abc"` không phải dạng số, `Double.parseDouble` không chuyển được.
  - Sửa: ở L0, chỉ nhập số. Muốn chương trình báo lỗi rồi hỏi lại thì cần `try/catch`, học ở bài 023 (`exceptions`).

# Tóm tắt

- `Scanner(System.in)` và `nextLine()` đọc một dòng nhập từ bàn phím hoặc qua ống `|`.
- `split(" ")` tách dòng thành `{"số", "phép_tính", "số"}`; `Double.parseDouble` chuyển thành số.
- `switch-case` chọn phép toán; `default` xử lý không hỗ trợ; chia cho 0 kiểm tra trước.
- `while (true)` lặp liên tục, `break` thoát khi nhập `q`; so sánh chuỗi dùng `equals`.
- `double[] history` kích thước 5 lưu kết quả; ngừng lưu khi đầy.

Bài này kết thúc khoá L0 java/core. Bài kế tiếp (L1): `011-methods` — tách logic thành phương thức.
