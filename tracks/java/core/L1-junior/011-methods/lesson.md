---
title: "Phương thức: tham số và giá trị trả về"
track: java/core
level: L1
prereqs:
  - tracks/java/core/L0-beginner/010-mini-project-calculator
status: verified
scene3d: null
sources:
  - https://dev.java/learn/classes-objects/defining-methods/  # khai báo phương thức, nạp chồng
  - https://dev.java/learn/classes-objects/calling-methods-constructors/  # tham số, truyền theo giá trị
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách một đoạn tính toán thành phương thức `static` có tham số và kiểu trả về.
- Phân biệt `return` với in ra màn hình, và dùng `void` đúng chỗ.
- Viết hai phương thức cùng tên khác tham số (nạp chồng).
- Giải thích vì sao gán lại tham số không đổi biến ở chỗ gọi.

# Giải thích

Máy tính ở bài 010 nằm trọn trong `main`. Thêm vài chức năng nữa là `main` dài hàng trăm dòng, và
cùng một công thức bị chép ở nhiều chỗ. **Phương thức** (method) đặt tên cho một đoạn code để viết
một lần, gọi nhiều lần.

## 1. Đọc một dòng khai báo

```java
static int add(int a, int b) {
    return a + b;
}
```

| Phần | Nghĩa |
|---|---|
| `static` | gọi được ngay, chưa cần tạo đối tượng (bài 012 giải thích thêm) |
| `int` đầu tiên | kiểu của kết quả trả về |
| `add` | tên, bắt đầu bằng chữ thường, thường là động từ |
| `int a, int b` | **tham số**: tên và kiểu của dữ liệu nhận vào |

Phương thức nằm trong lớp, ngang hàng với `main`, không nằm trong `main`. Thứ tự viết trước hay sau
không quan trọng.

## 2. `return` và `void`

`return` kết thúc phương thức và đưa giá trị về chỗ gọi. Java kiểm tra lúc biên dịch: đã khai báo
trả về `int` thì **mọi** đường đi đều phải `return` một `int`.

Phương thức chỉ làm việc gì đó, không trả kết quả, thì khai báo `void`. Nên để phương thức tính toán
trả về giá trị, còn việc in để chỗ gọi lo.

## 3. Nạp chồng

Java cho nhiều phương thức **cùng tên** nếu danh sách tham số khác nhau (số lượng hoặc kiểu). Đó là
**nạp chồng** (overloading). Trình biên dịch nhìn đối số để chọn. Java không có giá trị mặc định cho
tham số, nên đây là cách thay thế thường dùng.

## 4. Tham số nhận bản sao

Khi gọi `f(x)`, Java **chép giá trị** của `x` vào tham số. Gán lại tham số bên trong chỉ đổi bản
sao. Với mảng, thứ được chép là địa chỉ của mảng, nên sửa phần tử `a[0] = 9` thì chỗ gọi vẫn thấy.

# Ví dụ

Mỗi ví dụ là một thư mục trong `code/`; `bash code/run.sh` biên dịch, chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `demo/TicketPrice.java`

```java
public class TicketPrice {
    public static void main(String[] args) {
        System.out.println("Trẻ em: " + ticketPrice(5));
        System.out.println("Người lớn: " + ticketPrice(30));
        System.out.println("Người lớn, suất 3D: " + ticketPrice(30, 120000));

        int total = ticketPrice(5) + ticketPrice(30);
        printTotal(total);
    }

    static int ticketPrice(int age) {
        return ticketPrice(age, 80000);
    }

    static int ticketPrice(int age, int basePrice) {
        if (age < 6) {
            return 0;
        }
        if (age >= 60) {
            return basePrice / 2;
        }
        return basePrice;
    }

    static void printTotal(int total) {
        System.out.println("Tổng: " + total + " đồng");
    }
}
```

```text
Trẻ em: 0
Người lớn: 80000
Người lớn, suất 3D: 120000
Tổng: 80000 đồng
```

Vì sao viết thế này?

- `ticketPrice` trả về `int` nên cộng được hai kết quả. Nếu nó tự in thì không cộng được gì.
- Bản một tham số gọi bản hai tham số với giá thường. Công thức chỉ nằm một chỗ.
- Không cần `else`: `return` đã thoát rồi.
- `printTotal` chỉ in nên là `void`.
- `main` đặt trên cùng để người đọc thấy chương trình làm gì trước, chi tiết sau.

## Cùng làm (We Do): `weDo/ScoreReport.java`

Yêu cầu: `average` trả về trung bình của mảng điểm, mảng rỗng thì trả về 0. `rank` nhận điểm trung
bình và trả về xếp loại.

Điền các chỗ trống. Gợi ý: chia hai số `int` thì mất phần lẻ (bài 005).

```java
static ____ average(int[] scores) {
    if (scores.length == 0) {
        return 0;
    }
    int sum = 0;
    for (int score : scores) {
        sum += score;
    }
    return ____ / scores.length;
}

static ____ rank(double average) {
    if (average >= 8) {
        return "Giỏi";
    }
    ____ "Khá";
}
```

Đáp án (`weDo/ScoreReport.java`):

```java
public class ScoreReport {
    public static void main(String[] args) {
        double average = average(new int[] {8, 9, 8});
        System.out.printf("%.2f %s%n", average, rank(average));
        System.out.println(average(new int[0]));
    }

    static double average(int[] scores) {
        if (scores.length == 0) {
            return 0;
        }
        int sum = 0;
        for (int score : scores) {
            sum += score;
        }
        return (double) sum / scores.length;
    }

    static String rank(double average) {
        if (average >= 8) {
            return "Giỏi";
        }
        return "Khá";
    }
}
```

```text
8.33 Giỏi
0.0
```

`(double) sum` đổi trước rồi mới chia. Viết `(double) (sum / scores.length)` thì đã mất phần lẻ rồi
mới đổi.

## Tự làm (You Do)

1. **`youDo1/Even.java`** — `isEven(int n)` trả về `boolean`. In kết quả với 4 và 7. Kết quả: `true`,
   `false`.
2. **`youDo2/MaxOfThree.java`** — `max(int a, int b)` tự viết bằng `if`, rồi `max(int a, int b, int c)`
   gọi lại bản hai tham số. In `max(3, 9, 5)`. Kết quả: `9`.
3. **`youDo3/Repeat.java`** — `line(char symbol, int length)` trả về chuỗi lặp ký tự; `line(int length)`
   dùng dấu `-`. In `line('*', 5)` và `line(3)`. Kết quả: `*****`, `---`.
4. **`youDo4/CountPassed.java`** — `countPassed(int[] scores, int passMark)` đếm số điểm đạt. Với
   `{4, 5, 7, 9}` và mức 5, 8. Kết quả: `3`, `1`.

# Lỗi hay gặp

## 1. Có đường đi không `return`

Sai (`brokenMissingReturn/Sign.java`):

```java
public class Sign {
    public static void main(String[] args) {
        System.out.println(sign(5));
    }

    static String sign(int n) {
        if (n > 0) {
            return "dương";
        } else if (n < 0) {
            return "âm";
        }
    }
}
```

```text
error: missing return statement
```

Vì sao: khi `n` bằng 0, không nhánh nào `return`. Cách sửa: thêm `return "không";` ở cuối.

## 2. Dùng kết quả của phương thức `void`

Sai (`brokenVoidResult/Tax.java`):

```java
public class Tax {
    public static void main(String[] args) {
        int total = addTax(50000) + 1000;
        System.out.println(total);
    }

    static void addTax(int price) {
        System.out.println(price + price / 10);
    }
}
```

```text
error: 'void' type not allowed here
```

Vì sao: `addTax` in ra màn hình chứ không trả về gì để cộng. Cách sửa: đổi `void` thành `int` và
`return price + price / 10;`.

## 3. Tưởng gán tham số đổi được biến bên ngoài

Đoạn này chạy nhưng không như mong đợi (`wrongReassign/AddBonus.java`):

```java
public class AddBonus {
    public static void main(String[] args) {
        int score = 7;
        addBonus(score);
        System.out.println(score);

        int[] scores = {7};
        addBonus(scores);
        System.out.println(scores[0]);
    }

    static void addBonus(int score) {
        score = score + 1;
    }

    static void addBonus(int[] scores) {
        scores[0] = scores[0] + 1;
    }
}
```

```text
7
8
```

Vì sao: `score` bên trong là bản sao. Với mảng, bản sao là địa chỉ, vẫn trỏ tới cùng mảng. Cách sửa:
trả về giá trị mới, `score = addBonus(score);`. Cách này cũng dễ đọc hơn sửa mảng ngầm.

# Tóm tắt

- Khai báo: kiểu trả về, tên, tham số có kiểu. `void` khi không trả về gì.
- Mọi đường đi phải `return` đúng kiểu; trình biên dịch kiểm tra việc này.
- Nạp chồng: cùng tên, khác tham số; dùng thay cho giá trị mặc định.
- Tham số là bản sao; sửa phần tử mảng thì chỗ gọi thấy, gán lại tham số thì không.

Bài tiếp theo: `012-classes-and-objects` — gom dữ liệu và phương thức vào một kiểu của riêng bạn.
