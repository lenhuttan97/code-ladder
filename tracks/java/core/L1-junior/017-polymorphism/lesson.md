---
title: "Đa hình: một lời gọi, nhiều hành vi"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L1-junior/016-inheritance
status: verified
scene3d: null
sources:
  - https://dev.java/learn/inheritance/polymorphism/  # chọn phương thức lúc chạy
  - https://dev.java/learn/inheritance/objects/  # toString, equals của Object
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cất đối tượng lớp con vào biến kiểu lớp cha.
- Giải thích Java chọn bản phương thức nào lúc chạy.
- Thay một chuỗi `if` hỏi loại bằng phương thức ghi đè.
- Ghi đè `toString()` để in đối tượng, và dùng `instanceof` đúng chỗ.

# Giải thích

Bãi xe ở bài 016 có xe máy, xe tải, mai này có xe buýt. Nếu mỗi loại một mảng, một vòng lặp, thì thêm loại mới là sửa
khắp nơi. **Đa hình** (polymorphism) cho phép viết một vòng lặp cho mọi loại xe.

## 1. Biến kiểu cha giữ được đối tượng con

`Vehicle v = new Truck("51C-222", 8);` hợp lệ vì xe tải là một phương tiện. Có hai kiểu cần phân biệt:

- **Kiểu của biến** (`Vehicle`): quyết định bạn được **gọi** những phương thức nào. Trình biên dịch dùng kiểu này.
- **Kiểu thật của đối tượng** (`Truck`): quyết định bản nào được **chạy**.

## 2. Chọn lúc chạy

`v.fee(3)`: trình biên dịch chỉ kiểm tra `Vehicle` có `fee`. Lúc chạy, Java nhìn đối tượng thật, thấy `Truck` có bản
ghi đè, và chạy bản đó. Nhờ vậy một vòng lặp trên `Vehicle[]` tính đúng phí cho từng loại.

## 3. `toString()`

Mọi lớp Java đều kế thừa lớp `Object`. `Object` có sẵn `toString()`, và `System.out.println(x)` gọi nó. Bản mặc định
in tên lớp và một mã, như `Truck@1b6d3586`. Ghi đè để in thông tin có ích.

## 4. `instanceof`

`v instanceof Truck truck` hỏi "đối tượng này có phải xe tải không", đúng thì cất luôn vào biến `truck` để gọi phương
thức riêng. Dùng khi thật sự cần thứ chỉ lớp con có. Nếu thấy mình viết một chuỗi `instanceof` để chọn cách tính, hãy
chuyển phép tính thành phương thức ghi đè.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do)

File `demo/Delivery.java`:

```java
public class Delivery {
    private final String address;

    public Delivery(String address) {
        this.address = address;
    }

    public int fee(int kilometers) {
        return 5_000 * kilometers;
    }

    @Override
    public String toString() {
        return "Giao tới " + address;
    }
}
```

File `demo/ExpressDelivery.java`:

```java
public class ExpressDelivery extends Delivery {
    public ExpressDelivery(String address) {
        super(address);
    }

    @Override
    public int fee(int kilometers) {
        return super.fee(kilometers) * 2;
    }

    @Override
    public String toString() {
        return super.toString() + " (nhanh)";
    }
}
```

File `demo/PickupDelivery.java`:

```java
public class PickupDelivery extends Delivery {
    public PickupDelivery() {
        super("quầy");
    }

    @Override
    public int fee(int kilometers) {
        return 0;
    }
}
```

File `demo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Delivery[] deliveries = {
            new Delivery("Huế"),
            new ExpressDelivery("Vinh"),
            new PickupDelivery()
        };

        int total = 0;
        for (Delivery delivery : deliveries) {
            int fee = delivery.fee(4);
            total += fee;
            System.out.println(delivery + ": " + fee);
        }
        System.out.println("Tổng: " + total);
    }
}
```

```text
Giao tới Huế: 20000
Giao tới Vinh (nhanh): 40000
Giao tới quầy: 0
Tổng: 60000
```

Vì sao viết thế này?

- Mảng kiểu `Delivery[]` chứa được cả ba loại. Vòng lặp không có `if` nào.
- `delivery + ": "` nối chuỗi, Java tự gọi `toString()` của đúng loại.
- `PickupDelivery` không ghi đè `toString()` nên dùng bản của lớp cha.
- Thêm "giao bằng drone" là thêm một lớp và một phần tử mảng; `Main` không đổi gì khác.

## Cùng làm (We Do): bỏ chuỗi `if`

Yêu cầu: đoạn code dưới tính lương theo loại nhân viên bằng chuỗi. Viết lại bằng ba lớp.

```java
static long pay(String type, long base, int hours) {
    if (type.equals("fulltime")) { return base; }
    if (type.equals("hourly")) { return base * hours; }
    return 0;
}
```

Điền các chỗ trống. Gợi ý: số giờ chỉ có nghĩa với một loại, vậy nên nằm ở lớp nào?

```java
class HourlyWorker extends Worker {
    private final int ____;

    HourlyWorker(String name, long base, int hours) {
        ____;
        this.hours = hours;
    }

    ____
    long pay() {
        return ____;
    }
}
```

Đáp án, file `weDo/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Worker[] workers = {
            new Worker("Lan", 9_000_000),
            new HourlyWorker("Minh", 40_000, 100),
            new Volunteer("Hoa")
        };
        for (Worker worker : workers) {
            System.out.println(worker.name + ": " + worker.pay());
        }
    }
}

class Worker {
    final String name;
    final long base;

    Worker(String name, long base) {
        this.name = name;
        this.base = base;
    }

    long pay() {
        return base;
    }
}

class HourlyWorker extends Worker {
    private final int hours;

    HourlyWorker(String name, long base, int hours) {
        super(name, base);
        this.hours = hours;
    }

    @Override
    long pay() {
        return base * hours;
    }
}

class Volunteer extends Worker {
    Volunteer(String name) {
        super(name, 0);
    }
}
```

```text
Lan: 9000000
Minh: 4000000
Hoa: 0
```

Bản cũ gõ nhầm `"fulltme"` thì lương bằng 0 mà không báo gì. Bản mới gõ nhầm tên lớp là lỗi biên dịch.

## Tự làm (You Do)

1. **`youDo1/`** — `Animal.sound()` trả về `"..."`; `Dog` và `Cat` ghi đè; `Fish` không. Duyệt mảng `Animal[]`. Kết
   quả: `gâu`, `meo`, `...`.
2. **`youDo2/`** — ghi đè `toString()` cho lớp `Money(long amount)` để in `50000 đ`. In cả bằng `println(money)` lẫn
   nối chuỗi `"Giá: " + money`.
3. **`youDo3/`** — mảng `Delivery[]` của ví dụ mẫu; đếm số đơn giao nhanh bằng `instanceof`. Kết quả: `1`.
4. **`youDo4/`** — thêm lớp `FreeShipOver` kế thừa `Delivery`: miễn phí khi tổng đơn từ 300000, ngược lại tính như
   thường. Tổng đơn đưa vào constructor. Thử 500000 và 100000 với 4 km. Kết quả: `0`, `20000`.

# Lỗi hay gặp

## 1. Gọi phương thức riêng của lớp con qua biến kiểu cha

Sai, file `brokenChildMethod/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Animal pet = new Dog();
        pet.fetch();
    }
}

class Animal {
}

class Dog extends Animal {
    void fetch() {
        System.out.println("nhặt bóng");
    }
}
```

```text
error: cannot find symbol
```

Vì sao: kiểu của biến là `Animal`, mà `Animal` không có `fetch`. Cách sửa:
`if (pet instanceof Dog dog) { dog.fetch(); }`, hoặc khai báo biến kiểu `Dog` nếu lúc nào cũng là chó.

## 2. Ép kiểu sai

Sai, file `brokenCast/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Animal pet = new Cat();
        Dog dog = (Dog) pet;
        System.out.println(dog);
    }
}

class Animal {
}

class Dog extends Animal {
}

class Cat extends Animal {
}
```

```text
java.lang.ClassCastException: class Cat cannot be cast to class Dog
```

Vì sao: `(Dog)` không biến mèo thành chó, nó chỉ nói "tin tôi đi, đây là chó". Lúc chạy Java kiểm tra và từ chối. Cách
sửa: dùng `instanceof` thay cho ép kiểu trực tiếp.

## 3. Mong trường cũng đa hình

Đoạn này chạy nhưng gây bất ngờ, file `wrongField/Main.java`:

```java
public class Main {
    public static void main(String[] args) {
        Animal pet = new Dog();
        System.out.println(pet.kind);
        System.out.println(pet.getKind());
    }
}

class Animal {
    String kind = "động vật";

    String getKind() {
        return kind;
    }
}

class Dog extends Animal {
    String kind = "chó";

    @Override
    String getKind() {
        return kind;
    }
}
```

```text
động vật
chó
```

Vì sao: chỉ **phương thức** được chọn theo đối tượng thật; trường được chọn theo kiểu của biến. Cách sửa: để trường
`private`, không khai báo lại trường trùng tên ở lớp con.

# Tóm tắt

- Biến kiểu cha giữ được đối tượng con; kiểu biến quyết định gọi được gì, đối tượng thật quyết định chạy bản nào.
- Vòng lặp trên kiểu cha thay cho chuỗi `if` hỏi loại.
- Ghi đè `toString()` để `println` in ra thông tin có ích.
- `instanceof` có biến an toàn hơn ép kiểu; trường không đa hình.

Bài tiếp theo: `018-arraylist` — danh sách tự dài ra khi thêm phần tử.
