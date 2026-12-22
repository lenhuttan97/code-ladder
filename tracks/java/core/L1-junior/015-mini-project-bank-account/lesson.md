---
title: "Mini-project: tài khoản ngân hàng"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/012-classes-and-objects
  - tracks/java/core/L1-junior/013-constructors
  - tracks/java/core/L1-junior/014-encapsulation
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/creating-classes/  # lớp, constructor, private
  - https://docs.oracle.com/javase/specs/jls/se21/html/jls-4.html#jls-4.2.3  # double là số dấu phẩy động nhị phân
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Xây lớp `BankAccount` giữ bất biến "số dư không âm" trong mọi thao tác.
- Báo thao tác thất bại bằng giá trị trả về, không làm hỏng dữ liệu.
- Viết chương trình dòng lệnh dùng lớp đó, tách phần nhập xuất ra ngoài lớp.
- Giải thích vì sao tiền dùng `long`, không dùng `double`.

# Giải thích

Bài này ghép các bài 011–014 thành một chương trình nhỏ: mở tài khoản, gửi, rút, chuyển, xem số dư.

## 1. Thiết kế trước khi gõ

| Câu hỏi | Trả lời |
|---|---|
| Dữ liệu gì? | chủ tài khoản, số dư |
| Cái gì không đổi? | chủ tài khoản → `final` |
| Bất biến? | số dư luôn từ 0 trở lên |
| Thao tác? | `deposit`, `withdraw`, `transferTo` |
| Thất bại khi nào? | số tiền không dương, hoặc vượt số dư |

## 2. Tiền dùng `long`

`0.1 + 0.2` với `double` cho `0.30000000000000004`: `double` lưu theo hệ nhị phân nên không ghi đúng nhiều số
thập phân. Tiền Việt không có phần lẻ, dùng số nguyên là chính xác. Chọn `long` thay vì `int` vì `int` chỉ tới
khoảng 2,1 tỷ, một căn nhà đã vượt.

## 3. Lớp không biết tới bàn phím

`BankAccount` không có `Scanner` hay `System.out`. Nó chỉ giữ quy tắc. `Main` lo hỏi và in. Nhờ vậy cùng lớp này
dùng được cho ứng dụng web hay kiểm thử tự động.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: lớp tài khoản

File `demo/BankAccount.java`:

```java
public class BankAccount {
    private final String owner;
    private long balance;

    public BankAccount(String owner) {
        if (owner == null || owner.isBlank()) {
            throw new IllegalArgumentException("Tên chủ tài khoản không được trống");
        }
        this.owner = owner;
    }

    public boolean deposit(long amount) {
        if (amount <= 0) {
            return false;
        }
        balance += amount;
        return true;
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance) {
            return false;
        }
        balance -= amount;
        return true;
    }

    public boolean transferTo(BankAccount target, long amount) {
        if (!withdraw(amount)) {
            return false;
        }
        target.deposit(amount);
        return true;
    }

    public String getOwner() {
        return owner;
    }

    public long getBalance() {
        return balance;
    }
}
```

## Bước 2: thử lớp trước khi làm giao diện

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        BankAccount lan = new BankAccount("Lan");
        BankAccount minh = new BankAccount("Minh");

        System.out.println("Gửi: " + lan.deposit(300_000));
        System.out.println("Rút quá: " + lan.withdraw(500_000));
        System.out.println("Gửi số âm: " + lan.deposit(-1));
        System.out.println("Chuyển: " + lan.transferTo(minh, 100_000));
        System.out.println("Chuyển quá: " + minh.transferTo(lan, 900_000));

        System.out.println(lan.getOwner() + ": " + lan.getBalance());
        System.out.println(minh.getOwner() + ": " + minh.getBalance());
    }
}
```

```text
Gửi: true
Rút quá: false
Gửi số âm: false
Chuyển: true
Chuyển quá: false
Lan: 200000
Minh: 100000
```

Vì sao viết thế này?

- `300_000`: dấu gạch dưới chỉ để dễ đọc số.
- `withdraw` gộp hai điều kiện thất bại bằng `||`, kiểm tra xong mới trừ.
- `transferTo` gọi lại `withdraw` và `deposit` nên không lặp quy tắc. Rút **trước**: không đủ tiền thì dừng, người
  nhận chưa được cộng gì.
- Tổng tiền trước và sau vẫn là 300000. Đây là phép kiểm tra nhanh cho mọi bài chuyển khoản.

## Bước 3: chương trình dòng lệnh

File `app/BankApp.java`, dùng lại `BankAccount` ở bước 1:

```java
import java.util.Scanner;

public class BankApp {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.print("Tên bạn: ");
        BankAccount account = new BankAccount(scanner.nextLine());

        while (true) {
            System.out.print("Lệnh (gửi/rút/xem/thoát): ");
            String command = scanner.nextLine();
            if (command.equals("thoát")) {
                System.out.println("Tạm biệt!");
                break;
            }
            switch (command) {
                case "gửi" -> report(account.deposit(readAmount(scanner)));
                case "rút" -> report(account.withdraw(readAmount(scanner)));
                case "xem" -> System.out.println("Số dư: " + account.getBalance());
                default -> System.out.println("Không có lệnh này");
            }
        }
    }

    private static long readAmount(Scanner scanner) {
        System.out.print("Số tiền: ");
        return Long.parseLong(scanner.nextLine());
    }

    private static void report(boolean success) {
        System.out.println(success ? "Xong" : "Không thực hiện được");
    }
}
```

```console
Tên bạn: Lan
Lệnh (gửi/rút/xem/thoát): gửi
Số tiền: 200000
Xong
Lệnh (gửi/rút/xem/thoát): rút
Số tiền: 500000
Không thực hiện được
Lệnh (gửi/rút/xem/thoát): xem
Số dư: 200000
Lệnh (gửi/rút/xem/thoát): thoát
Tạm biệt!
```

`BankApp` không tự so số tiền với số dư: nó hỏi lớp và in câu trả lời. Gõ chữ vào chỗ số tiền thì chương trình
còn dừng với `NumberFormatException`; bài 023 xử lý việc đó.

## Cùng làm (We Do): hạn mức rút mỗi lần

Yêu cầu: thêm hạn mức rút tối đa mỗi lần. Hạn mức đặt khi tạo tài khoản, mặc định 2 triệu.

Điền các chỗ trống. Gợi ý: hạn mức có đổi sau khi tạo không?

```java
public class LimitedAccount {
    private ____ long limit;
    private long balance;

    public LimitedAccount(long limit) {
        this.limit = limit;
    }

    public LimitedAccount() {
        ____;
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance || ____) {
            return false;
        }
        balance -= amount;
        return true;
    }
}
```

Đáp án, file `weDo/LimitedAccount.java`:

```java
public class LimitedAccount {
    private final long limit;
    private long balance;

    public LimitedAccount(long limit) {
        this.limit = limit;
    }

    public LimitedAccount() {
        this(2_000_000);
    }

    public void deposit(long amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance || amount > limit) {
            return false;
        }
        balance -= amount;
        return true;
    }

    public long getBalance() {
        return balance;
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        LimitedAccount account = new LimitedAccount();
        account.deposit(5_000_000);
        System.out.println(account.withdraw(3_000_000));
        System.out.println(account.withdraw(2_000_000));
        System.out.println(account.getBalance());
    }
}
```

```text
false
true
3000000
```

Lớp này chép lại gần hết `BankAccount`. Bài 016 dạy cách viết chỉ phần khác biệt.

## Tự làm (You Do)

1. **`youDo1/`** — thêm phương thức đếm số giao dịch thành công (`getTransactionCount()`). Gửi 100, rút 500 (hỏng),
   rút 40. Kết quả: `2`.
2. **`youDo2/`** — thêm phí 1000 mỗi lần rút, tính vào điều kiện đủ tiền. Gửi 50000, rút 20000, rồi rút 29000. In
   `true`, `false`, và số dư `29000`.
3. **`youDo3/`** — viết `static BankAccount richest(BankAccount[] accounts)` trả về tài khoản nhiều tiền nhất. Dùng
   lại `BankAccount`. Ba người có 100, 900, 400. Kết quả: `Minh` (người thứ hai).

# Lỗi hay gặp

## 1. Dùng `double` cho tiền

Đoạn này chạy nhưng sai, file `wrongDouble/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        double balance = 0;
        for (int i = 0; i < 3; i++) {
            balance += 0.1;
        }
        System.out.println(balance);
        System.out.println(balance == 0.3);
    }
}
```

```text
0.30000000000000004
false
```

Vì sao: 0.1 không biểu diễn đúng được trong hệ nhị phân. Cách sửa: `long` theo đơn vị nhỏ nhất; cần phần thập phân
thì dùng lớp `BigDecimal`.

## 2. Bỏ qua kết quả trả về

Đoạn này chạy nhưng tạo ra tiền từ không khí, file `wrongIgnoredResult/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        BankAccount lan = new BankAccount("Lan");
        BankAccount minh = new BankAccount("Minh");
        lan.withdraw(100_000);
        minh.deposit(100_000);
        System.out.println(lan.getBalance() + " " + minh.getBalance());
    }
}
```

```text
0 100000
```

Vì sao: `withdraw` trả về `false` nhưng không ai xem. Cách sửa: kiểm tra kết quả, hoặc gọi `transferTo` đã làm sẵn
việc này. Bài 023 dùng ngoại lệ để lỗi không bị bỏ qua im lặng.

## 3. Tràn số `int`

Đoạn này chạy nhưng ra số âm, file `wrongOverflow/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        int balance = 2_000_000_000;
        balance += 500_000_000;
        System.out.println(balance);
    }
}
```

```text
-1794967296
```

Vì sao: vượt mức lớn nhất của `int` thì quay vòng về số âm, Java không báo gì. Cách sửa: dùng `long`.

# Tóm tắt

- Liệt kê dữ liệu, bất biến, thao tác, cách thất bại trước khi viết lớp.
- Kiểm tra trước, đổi dữ liệu sau; chuyển khoản thì rút trước.
- Tiền là `long`.
- Lớp giữ quy tắc, `Main` lo nhập xuất.

Bài tiếp theo: `016-inheritance` — dùng lại một lớp có sẵn mà không chép code.
