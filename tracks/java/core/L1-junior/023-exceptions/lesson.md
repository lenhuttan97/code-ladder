---
title: "Ngoại lệ: bắt, ném và đọc stack trace"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/017-polymorphism
status: verified
scene3d: null
sources:
  - https://dev.java/learn/exceptions/  # try, catch, finally, checked và unchecked
  - https://dev.java/learn/exceptions/catching-handling/  # try-with-resources, bắt nhiều loại
  - https://dev.java/learn/debugging/  # breakpoint
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Bắt đúng loại ngoại lệ bằng `try`/`catch` để chương trình chạy tiếp.
- Ném ngoại lệ khi dữ liệu sai và tự viết một loại ngoại lệ.
- Phân biệt checked với unchecked và biết khi nào phải khai báo `throws`.
- Đọc stack trace để tìm dòng cần sửa, và đặt breakpoint trong IDE.

# Giải thích

`withdraw` ở bài 015 trả về `false` khi thất bại, và ta đã thấy chỗ gọi quên kiểm tra thì tiền sinh ra từ không khí. **Ngoại lệ**
(exception) là cách báo lỗi không thể bị bỏ qua im lặng: không ai xử lý thì chương trình dừng.

## 1. Bắt lỗi

```java
try {
    int age = Integer.parseInt(text);
} catch (NumberFormatException e) {
    System.out.println("Hãy nhập số");
}
```

Gặp lỗi trong `try`, Java bỏ các dòng còn lại và tìm `catch` có loại phù hợp. Không có thì lỗi đi ngược ra phương thức đã gọi, rồi
ra tiếp, tới `main` thì chương trình dừng. `e.getMessage()` là nội dung lỗi.

`finally` luôn chạy dù có lỗi hay không. Với thứ cần đóng như file, dùng `try (Scanner s = ...) { }`: Java tự đóng khi ra khỏi
khối.

## 2. Ném lỗi

`throw new IllegalArgumentException("Số tiền phải lớn hơn 0")` dừng phương thức ngay. Hai loại có sẵn hay dùng:

- `IllegalArgumentException`: đối số đưa vào không hợp lệ.
- `IllegalStateException`: đối tượng đang ở trạng thái không cho phép, ví dụ rút tiền từ tài khoản đã khóa.

## 3. Checked và unchecked

| | Unchecked | Checked |
|---|---|---|
| Kế thừa | `RuntimeException` | `Exception` (không qua `RuntimeException`) |
| Trình biên dịch bắt xử lý? | không | có: `catch` hoặc khai báo `throws` |
| Ví dụ | `NullPointerException`, `IllegalArgumentException` | `IOException` |
| Thường do | lỗi lập trình, dữ liệu sai | chuyện bên ngoài: file, mạng |

`void load() throws IOException` nghĩa là "tôi không tự xử lý, ai gọi tôi thì lo".

## 4. Đọc stack trace

**Stack trace** liệt kê các phương thức đang chạy lúc lỗi xảy ra. Dòng đầu là loại lỗi và nội dung. Các dòng `at ...` bên dưới: trên
cùng là nơi ném lỗi, xuống dần là nơi đã gọi. Tìm dòng `at` **đầu tiên thuộc file của bạn**, trong ngoặc có tên file và số dòng.

Muốn xem giá trị biến lúc đó: bấm vào lề trái cạnh số dòng trong IDE để đặt **breakpoint**, chạy ở chế độ Debug. Chương trình dừng
trước dòng đó, cửa sổ Variables hiện mọi biến; Step Over đi từng dòng.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/InsufficientFundsException.java`:

```java
public class InsufficientFundsException extends RuntimeException {
    private final long missing;

    public InsufficientFundsException(long missing) {
        super("Thiếu " + missing + " đồng");
        this.missing = missing;
    }

    public long getMissing() {
        return missing;
    }
}
```

File `demo/Account.java`:

```java
public class Account {
    private long balance;

    public Account(long balance) {
        this.balance = balance;
    }

    public void withdraw(long amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("Số tiền phải lớn hơn 0: " + amount);
        }
        if (amount > balance) {
            throw new InsufficientFundsException(amount - balance);
        }
        balance -= amount;
    }

    public long getBalance() {
        return balance;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Account account = new Account(100);
        for (String text : new String[] {"30", "abc", "-5", "500"}) {
            try {
                account.withdraw(Long.parseLong(text));
                System.out.println("Rút " + text + " xong");
            } catch (NumberFormatException e) {
                System.out.println("'" + text + "' không phải số");
            } catch (InsufficientFundsException e) {
                System.out.println("Cần nạp thêm " + e.getMissing());
            } catch (IllegalArgumentException e) {
                System.out.println("Từ chối: " + e.getMessage());
            }
        }
        System.out.println("Số dư: " + account.getBalance());
    }
}
```

```text
Rút 30 xong
'abc' không phải số
Từ chối: Số tiền phải lớn hơn 0: -5
Cần nạp thêm 430
Số dư: 70
```

Vì sao viết thế này?

- `withdraw` giờ là `void`: xong bình thường nghĩa là thành công. Không còn giá trị `boolean` để quên.
- `InsufficientFundsException` mang theo số tiền thiếu, chỗ gọi dùng luôn thay vì tách từ chuỗi thông báo.
- `NumberFormatException` đứng **trước** `IllegalArgumentException` vì nó là lớp con. Đảo lại, trình biên dịch báo khối sau không bao
  giờ tới được.
- `try` nằm trong vòng lặp nên một dòng sai không làm dừng các dòng sau.
- Kiểm tra trước, trừ sau: mọi lần thất bại đều giữ nguyên số dư.

## Cùng làm (We Do): nhập tuổi

Yêu cầu: `parseAge` nhận chuỗi, trả về tuổi từ 0 tới 150. Chuỗi sai hay ngoài khoảng đều ném `InvalidAgeException`, một ngoại lệ
**checked**.

Điền các chỗ trống. Gợi ý: checked thì kế thừa lớp nào, và phương thức phải khai báo thêm gì?

```java
class InvalidAgeException extends ____ {
    InvalidAgeException(String message) {
        ____;
    }
}

static int parseAge(String text) ____ InvalidAgeException {
    int age;
    try {
        age = Integer.parseInt(text);
    } catch (____ e) {
        throw new InvalidAgeException("Không phải số: " + text);
    }
    if (age < 0 || age > 150) {
        ____ new InvalidAgeException("Ngoài khoảng 0-150: " + age);
    }
    return age;
}
```

Đáp án, file `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        for (String text : new String[] {"20", "hai", "200"}) {
            try {
                System.out.println("Tuổi " + parseAge(text));
            } catch (InvalidAgeException e) {
                System.out.println(e.getMessage());
            }
        }
    }

    static int parseAge(String text) throws InvalidAgeException {
        int age;
        try {
            age = Integer.parseInt(text);
        } catch (NumberFormatException e) {
            throw new InvalidAgeException("Không phải số: " + text);
        }
        if (age < 0 || age > 150) {
            throw new InvalidAgeException("Ngoài khoảng 0-150: " + age);
        }
        return age;
    }
}

class InvalidAgeException extends Exception {
    InvalidAgeException(String message) {
        super(message);
    }
}
```

```text
Tuổi 20
Không phải số: hai
Ngoài khoảng 0-150: 200
```

Thử xóa `try`/`catch` trong `main`: chương trình không biên dịch nữa. Đó là điều checked mang lại, đổi lại là code dài hơn.

## Tự làm (You Do)

1. **`youDo1/`** — viết `static int sumValid(String[] texts)` cộng các chuỗi là số nguyên, bỏ qua chuỗi sai và in từng chuỗi bị bỏ. Với
   `"3"`, `"x"`, `"4"`. Kết quả: `Bỏ x`, `7`.
2. **`youDo2/`** — đoán thứ tự rồi chạy: hàm `f(int n)` in `A` trong `try` trước khi chia `10 / n`, in `B` trong `catch`, in `C` trong
   `finally`. Gọi `f(2)` rồi `f(0)`. Kết quả: `A`, `C`, `A`, `B`, `C`.
3. **`youDo3/`** — lớp `Door` có `open()` và `close()`; mở cửa đang mở thì ném `IllegalStateException("Cửa đang mở")`. Mở hai lần, bắt lỗi
   và in thông báo. Kết quả: `Cửa đang mở`.
4. **`youDo4/`** — đọc file `khong-co.txt` bằng `Files.readString(Path.of(...))`; bắt `IOException` và in `Không đọc được file`. Kết quả:
   `Không đọc được file`.

# Lỗi hay gặp

## 1. Nuốt lỗi

Đoạn này chạy nhưng giấu mất vấn đề, file `wrongSwallow/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        int total = 0;
        for (String text : new String[] {"100", "2OO", "300"}) {
            try {
                total += Integer.parseInt(text);
            } catch (Exception e) {
            }
        }
        System.out.println("Tổng: " + total);
    }
}
```

```text
Tổng: 400
```

Vì sao: `"2OO"` gõ bằng chữ O, bị bỏ qua mà không ai biết tổng thiếu 200. `catch (Exception e)` còn bắt luôn cả lỗi lập trình. Cách
sửa: bắt đúng `NumberFormatException` và ít nhất in ra dòng bị bỏ.

## 2. Không xử lý checked exception

Sai, file `brokenChecked/Main.java`:

```java
import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) {
        String text = Files.readString(Path.of("notes.txt"));
        System.out.println(text);
    }
}
```

```text
error: unreported exception IOException; must be caught or declared to be thrown
```

Vì sao: đọc file có thể hỏng vì lý do ngoài tầm kiểm soát, Java buộc bạn quyết định. Cách sửa: `try`/`catch` nếu biết cách xử lý;
không thì thêm `throws IOException` vào phương thức.

## 3. Đọc stack trace sai chỗ

Chạy file `brokenTrace/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(average("8,x,7"));
    }

    static double average(String line) {
        double sum = 0;
        String[] parts = line.split(",");
        for (String part : parts) {
            sum += Integer.parseInt(part);
        }
        return sum / parts.length;
    }
}
```

```text
java.lang.NumberFormatException: For input string: "x"
```

Các dòng tiếp theo bắt đầu bằng `at java.base/...parseInt`, rồi mới tới `at Main.average(Main.java:10)` và `at Main.main(Main.java:3)`.
Vì sao dễ nhầm: những dòng trên cùng nằm trong thư viện, không phải chỗ cần sửa. Cách đọc: bỏ qua `java.base`, dòng đầu tiên của bạn
là `Main.java:10`; giá trị gây lỗi là `"x"`, và nó đến từ dữ liệu ở dòng 3.

# Tóm tắt

- `try`/`catch` bắt loại cụ thể, loại con đặt trước loại cha; `finally` luôn chạy.
- `throw` ngay khi phát hiện dữ liệu sai; loại riêng kế thừa `RuntimeException` hoặc `Exception`.
- Checked phải `catch` hoặc `throws`; unchecked thì không bắt buộc.
- Stack trace: tìm dòng `at` đầu tiên thuộc file của mình; breakpoint để xem biến.
- Không để `catch` trống.

Bài tiếp theo: `024-mini-project-payment` — interface, enum và ngoại lệ trong một chương trình.
