---
title: "Kế thừa: dùng lại lớp có sẵn"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/015-mini-project-bank-account
status: verified
scene3d: null
sources:
  - https://dev.java/learn/inheritance/what-is-inheritance/  # extends, lớp cha và lớp con
  - https://dev.java/learn/inheritance/overriding/  # ghi đè, @Override, super
  - https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html  # protected
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết lớp con bằng `extends`, chỉ thêm phần khác biệt.
- Gọi constructor và phương thức của lớp cha bằng `super`.
- Ghi đè phương thức với `@Override`.
- Quyết định khi nào không nên kế thừa.

# Giải thích

Bài 015 có `LimitedAccount` chép lại gần hết `BankAccount` chỉ để thêm một điều kiện. Sửa lỗi ở lớp này thì phải nhớ
sửa lớp kia. **Kế thừa** (inheritance) cho một lớp nhận sẵn mọi thứ của lớp khác.

## 1. `extends`

`class Truck extends Vehicle` nghĩa là `Truck` là một loại `Vehicle`. `Vehicle` là **lớp cha**, `Truck` là **lớp
con**. Lớp con có sẵn các trường và phương thức của lớp cha, rồi thêm cái riêng. Mỗi lớp Java chỉ có một lớp cha.

Trường `private` của lớp cha vẫn nằm trong đối tượng con, nhưng code của lớp con không đọc thẳng được; phải qua
phương thức. Mức `protected` cho lớp con truy cập, nhưng hãy giữ `private` trước, chỉ nới ra khi cần.

## 2. `super(...)`

Constructor không được kế thừa. Constructor của lớp con phải gọi constructor của lớp cha bằng `super(...)` ở dòng
đầu tiên, để phần thuộc lớp cha được khởi tạo trước. Không ghi thì Java tự chèn `super()`; lớp cha không có
constructor rỗng là lỗi biên dịch.

## 3. Ghi đè và `@Override`

Lớp con viết lại một phương thức của lớp cha với **cùng tên, cùng tham số**: đó là **ghi đè** (override). Trong đó,
`super.fee(hours)` gọi bản của lớp cha.

`@Override` đặt trên phương thức nhờ trình biên dịch kiểm tra rằng bạn thật sự đang ghi đè. Gõ sai tên một chữ là bị
báo ngay. Luôn viết nó.

## 4. Khi nào không kế thừa

Thử câu "A **là một** B". "Xe tải là một phương tiện": hợp lý. "Bãi xe là một mảng xe": không, bãi xe **có** nhiều
xe, nên dùng một trường. Kế thừa chỉ để mượn vài phương thức sẽ kéo theo cả những thứ bạn không muốn. Cất đối tượng
kia vào một trường gọi là **thành phần** (composition), và thường là lựa chọn an toàn hơn.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Vehicle.java`:

```java
public class Vehicle {
    private final String plate;
    private final int hourlyRate;

    public Vehicle(String plate, int hourlyRate) {
        this.plate = plate;
        this.hourlyRate = hourlyRate;
    }

    public int fee(int hours) {
        return hourlyRate * hours;
    }

    public String getPlate() {
        return plate;
    }
}
```

File `demo/Truck.java`:

```java
public class Truck extends Vehicle {
    private final int tons;

    public Truck(String plate, int tons) {
        super(plate, 20_000);
        this.tons = tons;
    }

    @Override
    public int fee(int hours) {
        return super.fee(hours) + tons * 5_000;
    }

    public boolean needsWeighing() {
        return tons > 5;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Vehicle bike = new Vehicle("59A-111", 5_000);
        Truck truck = new Truck("51C-222", 8);

        System.out.println(bike.getPlate() + ": " + bike.fee(3));
        System.out.println(truck.getPlate() + ": " + truck.fee(3));
        System.out.println("Cần cân xe: " + truck.needsWeighing());
    }
}
```

```text
59A-111: 15000
51C-222: 100000
Cần cân xe: true
```

Vì sao viết thế này?

- `Truck` không có `plate` hay `getPlate()`, nhưng `truck.getPlate()` vẫn chạy: nó nhận từ `Vehicle`.
- Giá giờ của xe tải luôn là 20000 nên `Truck` tự đưa vào `super(...)`, người tạo không cần biết.
- `fee` dùng lại công thức của lớp cha rồi cộng phụ phí. Sau này lớp cha thêm giờ miễn phí, xe tải cũng được hưởng.
- `needsWeighing` chỉ có ở `Truck`; gọi trên `bike` là lỗi biên dịch.

## Cùng làm (We Do): viết lại tài khoản có hạn mức

Yêu cầu: viết `LimitedAccount` của bài 015 bằng cách kế thừa một `Account` đơn giản.

Điền các chỗ trống. Gợi ý: `balance` là `private` ở lớp cha, vậy ai sẽ kiểm tra số dư?

```java
public class LimitedAccount ____ Account {
    private final long limit;

    public LimitedAccount(String owner, long limit) {
        ____;
        this.limit = limit;
    }

    ____
    public boolean withdraw(long amount) {
        if (amount > limit) {
            return false;
        }
        return ____;
    }
}
```

Lớp cha, file `weDo/Account.java`:

```java
public class Account {
    private final String owner;
    private long balance;

    public Account(String owner) {
        this.owner = owner;
    }

    public void deposit(long amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public boolean withdraw(long amount) {
        if (amount <= 0 || amount > balance) {
            return false;
        }
        balance -= amount;
        return true;
    }

    public String describe() {
        return owner + ": " + balance;
    }
}
```

Đáp án, file `weDo/LimitedAccount.java`:

```java
public class LimitedAccount extends Account {
    private final long limit;

    public LimitedAccount(String owner, long limit) {
        super(owner);
        this.limit = limit;
    }

    @Override
    public boolean withdraw(long amount) {
        if (amount > limit) {
            return false;
        }
        return super.withdraw(amount);
    }
}
```

File `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        LimitedAccount lan = new LimitedAccount("Lan", 200);
        lan.deposit(1000);
        System.out.println(lan.withdraw(300));
        System.out.println(lan.withdraw(150));
        System.out.println(lan.describe());
    }
}
```

```text
false
true
Lan: 850
```

Lớp con chỉ còn đúng phần khác biệt. Mọi quy tắc về số dư vẫn ở một chỗ.

## Tự làm (You Do)

1. **`youDo1/`** — `Employee(String name, long salary)` có `monthlyPay()`. `Salesperson` thêm hoa hồng và ghi đè
   `monthlyPay()` bằng lương cộng hoa hồng, dùng `super`. Lương 10 triệu, hoa hồng 2 triệu. Kết quả: `12000000`.
2. **`youDo2/`** — `Ticket(int price)` có `getPrice()`. `StudentTicket` giảm một nửa bằng cách truyền giá đã giảm vào
   `super(...)`, không ghi đè gì. Giá gốc 80000. Kết quả: `40000`.
3. **`youDo3/`** — lớp `ParkingLot` **có** mảng `Vehicle[]` (dùng lại lớp ở ví dụ mẫu), không kế thừa gì. `park(...)`
   trả về `false` khi đầy; `totalFee(int hours)` cộng phí. Sức chứa 2, thử gửi 3 xe máy giá 5000, tính 2 giờ. In kết
   quả lần gửi thứ ba và tổng phí. Kết quả: `false`, `20000`.

# Lỗi hay gặp

## 1. Quên gọi `super(...)`

Sai, file `brokenNoSuper/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Truck("51C-222").plate);
    }
}

class Vehicle {
    String plate;

    Vehicle(String plate) {
        this.plate = plate;
    }
}

class Truck extends Vehicle {
    Truck(String plate) {
    }
}
```

```text
error: constructor Vehicle in class Vehicle cannot be applied to given types;
```

Vì sao: Java chèn `super()` nhưng `Vehicle` không có constructor rỗng. Cách sửa: `super(plate);` ở dòng đầu.

## 2. Tưởng đã ghi đè

Sai, file `brokenOverride/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Truck().fee(2));
    }
}

class Vehicle {
    int fee(int hours) {
        return 5_000 * hours;
    }
}

class Truck extends Vehicle {
    @Override
    int fee(long hours) {
        return 20_000 * (int) hours;
    }
}
```

```text
error: method does not override or implement a method from a supertype
```

Vì sao: tham số `long` khác `int`, nên đây là nạp chồng, không phải ghi đè. Không có `@Override`, chương trình vẫn
biên dịch và âm thầm tính 10000. Cách sửa: giữ đúng kiểu tham số.

## 3. Đọc trường `private` của lớp cha

Sai, file `brokenPrivateParent/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        System.out.println(new Savings().interest());
    }
}

class Account {
    private long balance = 1000;
}

class Savings extends Account {
    long interest() {
        return balance / 100;
    }
}
```

```text
error: balance has private access in Account
```

Vì sao: `private` là chỉ trong lớp đó, lớp con cũng không ngoại lệ. Cách sửa: thêm `getBalance()` ở lớp cha rồi gọi.

# Tóm tắt

- `class Con extends Cha`: nhận sẵn, chỉ viết phần khác.
- `super(...)` ở dòng đầu constructor; `super.phuongThuc()` gọi bản của lớp cha.
- Ghi đè thì cùng tên, cùng tham số, và luôn có `@Override`.
- "Là một" thì kế thừa, "có" thì dùng trường.

Bài tiếp theo: `017-polymorphism` — xử lý nhiều loại đối tượng bằng cùng một đoạn code.
