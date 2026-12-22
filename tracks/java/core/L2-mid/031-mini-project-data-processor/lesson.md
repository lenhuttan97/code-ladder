---
title: "Mini-project: bộ xử lý dữ liệu bán hàng"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L2-mid/025-collections-framework
  - tracks/java/core/L2-mid/026-generics
  - tracks/java/core/L2-mid/027-comparable-and-comparator
  - tracks/java/core/L2-mid/028-lambdas
  - tracks/java/core/L2-mid/029-streams
  - tracks/java/core/L2-mid/030-records
status: verified
scene3d: null
sources:
  - https://www.freecodecamp.org/news/functional-programming-in-java
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/stream/Collectors.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô hình hóa dữ liệu bằng record có kiểm tra.
2. Viết bộ đọc dùng generics và lambda, dùng lại được cho loại dữ liệu khác.
3. Viết báo cáo bằng stream: gom nhóm, xếp hạng, tìm lớn nhất.
4. Báo lại dòng hỏng kèm lý do thay vì dừng hoặc im lặng.

# Giải thích

Đầu vào là CSV bán hàng, có vài dòng hỏng như dữ liệu thật:

```text
2026-01-05,Huế,trà,10,30000
hỏng rồi
2026-02-02,Huế,trà,-1,30000
```

Yêu cầu: tổng tiền theo tháng và theo cửa hàng, sản phẩm bán chạy của một cửa hàng, đơn lớn nhất, và danh sách dòng bị bỏ kèm lý do.

## Công cụ cho từng phần

Tự trả lời trước khi nhìn cột phải:

| Phần | Công cụ | Bài |
|---|---|---|
| một dòng bán hàng | `record` có constructor kiểm tra | 030 |
| đọc mọi loại CSV | phương thức generic nhận `Function<String, T>` | 026, 028 |
| gom theo tiêu chí bất kỳ | `Function<Sale, K>` và `groupingBy` | 028, 029 |
| xếp hạng | `Comparator` hai tiêu chí | 027 |
| đơn lớn nhất, có thể không có | `Optional` | 029 |

Ý chính: `totalBy(sales, Sale::month)` và `totalBy(sales, Sale::shop)` dùng **chung** một phương thức. Tiêu chí gom là tham số.

# Ví dụ

## Ví dụ mẫu (I Do): `SalesReport.java`

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.TreeMap;
import java.util.function.Function;
import java.util.function.Predicate;
import java.util.stream.Collectors;

public class SalesReport {
    record Sale(String date, String shop, String product, int quantity, int unitPrice) {
        Sale {
            if (quantity <= 0 || unitPrice <= 0) {
                throw new IllegalArgumentException("số lượng và giá phải dương");
            }
        }

        long total() {
            return (long) quantity * unitPrice;
        }

        String month() {
            return date.substring(0, 7);
        }
    }

    record BadLine(int number, String text, String reason) {}

    /** Parsed rows, plus every line that could not be read. */
    record ParseResult<T>(List<T> rows, List<BadLine> badLines) {}

    record ProductTotal(String product, long total) {}

    static <T> ParseResult<T> parse(String text, Function<String, T> parseLine) {
        List<T> rows = new ArrayList<>();
        List<BadLine> badLines = new ArrayList<>();
        int number = 0;
        for (String line : text.lines().toList()) {
            number++;
            if (line.isBlank()) {
                continue;
            }
            try {
                rows.add(parseLine.apply(line));
            } catch (IllegalArgumentException error) {
                badLines.add(new BadLine(number, line, error.getMessage()));
            }
        }
        return new ParseResult<>(List.copyOf(rows), List.copyOf(badLines));
    }

    static Sale parseSale(String line) {
        String[] parts = line.split(",", -1);
        if (parts.length != 5) {
            throw new IllegalArgumentException("cần 5 cột, có " + parts.length);
        }
        if (!parts[0].matches("\\d{4}-\\d{2}-\\d{2}")) {
            throw new IllegalArgumentException("ngày sai: " + parts[0]);
        }
        return new Sale(parts[0], parts[1].strip(), parts[2].strip(),
                Integer.parseInt(parts[3].strip()), Integer.parseInt(parts[4].strip()));
    }

    static <K extends Comparable<K>> Map<K, Long> totalBy(List<Sale> sales, Function<Sale, K> key) {
        return sales.stream().collect(Collectors.groupingBy(key, TreeMap::new, Collectors.summingLong(Sale::total)));
    }

    static List<ProductTotal> topProducts(List<Sale> sales, Predicate<Sale> filter, int count) {
        return totalBy(sales.stream().filter(filter).toList(), Sale::product).entrySet().stream()
                .map(entry -> new ProductTotal(entry.getKey(), entry.getValue()))
                .sorted(Comparator.comparingLong(ProductTotal::total).reversed().thenComparing(ProductTotal::product))
                .limit(count)
                .toList();
    }

    static Optional<Sale> largest(List<Sale> sales) {
        return sales.stream().max(Comparator.comparingLong(Sale::total));
    }

    static final String SAMPLE = """
            2026-01-05,Huế,trà,10,30000
            2026-01-09,Huế,bánh,4,45000
            2026-01-20,Đà Lạt,trà,3,30000
            hỏng rồi
            2026-02-02,Huế,trà,-1,30000

            2026-02-11,Đà Lạt,sữa,12,25000
            2026-02-12,Đà Lạt,bánh,hai,45000
            """;

    public static void main(String[] args) {
        ParseResult<Sale> result = parse(SAMPLE, SalesReport::parseSale);
        List<Sale> sales = result.rows();

        System.out.println("Đọc được " + sales.size() + " dòng");
        result.badLines().forEach(bad -> System.out.println("  bỏ dòng " + bad.number() + ": " + bad.reason()));
        System.out.println("Theo tháng:    " + totalBy(sales, Sale::month));
        System.out.println("Theo cửa hàng: " + totalBy(sales, Sale::shop));
        topProducts(sales, sale -> sale.shop().equals("Huế"), 2)
                .forEach(top -> System.out.println("  Huế bán " + top.product() + ": " + top.total()));
        System.out.println("Đơn lớn nhất: " + largest(sales).map(Sale::product).orElse("không có"));
    }
}
```

Kết quả của `SalesReport.java`:

```
Đọc được 4 dòng
  bỏ dòng 4: cần 5 cột, có 1
  bỏ dòng 5: số lượng và giá phải dương
  bỏ dòng 8: For input string: "hai"
Theo tháng:    {2026-01=570000, 2026-02=300000}
Theo cửa hàng: {Huế=480000, Đà Lạt=390000}
  Huế bán trà: 300000
  Huế bán bánh: 180000
Đơn lớn nhất: trà
```

Lý do của từng quyết định:

- `Sale` tự từ chối số lượng âm, nên không nơi nào trong báo cáo phải kiểm tra lại.
- `parse` chỉ biết "một dòng thành một `T`". Nó lo đánh số dòng và gom lỗi. `parseSale` lo ý nghĩa của các cột.
- Bắt `IllegalArgumentException`: `NumberFormatException` là lớp con của nó, nên chữ `hai` cũng được bắt. Lỗi khác, như `NullPointerException`, vẫn nổ ra vì đó là bug.
- `(long) quantity * unitPrice` ép kiểu **trước** khi nhân.
- `TreeMap` để tháng luôn in theo thứ tự.

## Cùng làm (We Do): doanh thu theo sản phẩm từ 200 000 trở lên

Dùng lại các phương thức có sẵn, không viết vòng lặp:

```java
totalBy(sales, ____).entrySet().stream()
        .filter(entry -> ____)
        .forEach(entry -> System.out.println(entry.getKey() + " " + entry.getValue()));
```

Gợi ý: ngưỡng áp lên **tổng** của sản phẩm, không phải lên từng dòng. Vậy lọc trước hay sau khi gom?

Đáp án: `Sale::product`, `entry.getValue() >= 200_000`. Lọc sau khi gom, giống `HAVING` trong SQL.

## Tự làm (You Do)

1. Viết các phép kiểm tra cho `parse`, `totalBy`, `topProducts`, `largest`. Nghĩ tới: dòng trống, dòng hỏng, danh sách rỗng, hai sản phẩm bằng tổng, số rất lớn.
2. Đọc một loại CSV khác, `mã,tên khách,thành phố`, bằng chính phương thức `parse`. Phải viết thêm những gì?
3. Thêm `averageBy(sales, key)`. Có thể gộp với `totalBy` thành một phương thức nhận `Collector` không?

Lời giải bài 1 (`Checks.java`):

```java
import java.util.List;
import java.util.Map;

/** Exercise solution: small checks without a test library. Run with: java -cp <classes> Checks. */
public class Checks {
    static void check(String name, Object actual, Object expected) {
        if (!actual.equals(expected)) {
            throw new AssertionError(name + ": nhận " + actual + ", cần " + expected);
        }
        System.out.println("ok " + name);
    }

    public static void main(String[] args) {
        var good = SalesReport.parse("2026-01-05, Huế ,trà,2,10\n\n2026-02-01,Huế,trà,1,10", SalesReport::parseSale);
        check("đọc dòng tốt, bỏ dòng trống", good.rows().size(), 2);
        check("cắt khoảng trắng", good.rows().get(0).shop(), "Huế");
        check("tổng theo tháng", SalesReport.totalBy(good.rows(), SalesReport.Sale::month),
                Map.of("2026-01", 20L, "2026-02", 10L));

        var bad = SalesReport.parse("x\n2026-1-1,a,b,1,1\n2026-01-01,a,b,1,\n2026-01-01,a,b,0,5", SalesReport::parseSale);
        check("dòng hỏng được giữ lại", bad.badLines().stream().map(SalesReport.BadLine::number).toList(), List.of(1, 2, 3, 4));

        var large = List.of(new SalesReport.Sale("2026-01-01", "a", "b", 100_000, 100_000));
        check("không tràn số", SalesReport.largest(large).orElseThrow().total(), 10_000_000_000L);
        check("không có đơn nào", SalesReport.largest(List.of()).isEmpty(), true);
        check("bằng nhau thì theo tên", SalesReport.topProducts(List.of(
                new SalesReport.Sale("2026-01-01", "a", "z", 1, 5),
                new SalesReport.Sale("2026-01-01", "a", "b", 1, 5)), sale -> true, 1).get(0).product(), "b");
    }
}
```

`run.sh` biên dịch nó cùng `SalesReport.java`. Bài 035 sẽ thay hàm `check` tự viết bằng JUnit. Bài 2: một record `Customer` và một phương thức `parseCustomer`; `parse` không đổi. Bài 3: có, `groupBy(sales, key, collector)`.

# Lỗi hay gặp

```java
import java.util.List;

public class Misconceptions {
    public static void main(String[] args) {
        int quantity = 100_000;
        int price = 100_000;
        System.out.println("nhân int bị tràn: " + quantity * price);
        System.out.println("ép kiểu quá muộn: " + (long) (quantity * price));
        System.out.println("ép kiểu trước:    " + (long) quantity * price);

        System.out.println("split bỏ cột trống ở cuối: " + "a,b,,".split(",").length
                + ", thêm -1: " + "a,b,,".split(",", -1).length);

        List<String> lines = List.of("5", "x", "7");
        int sum = 0;
        for (String line : lines) {
            try {
                sum += Integer.parseInt(line);
            } catch (NumberFormatException ignored) {
            }
        }
        System.out.println("tổng im lặng thiếu một dòng: " + sum);
    }
}
```

Kết quả của `Misconceptions.java`:

```
nhân int bị tràn: 1410065408
ép kiểu quá muộn: 1410065408
ép kiểu trước:    10000000000
split bỏ cột trống ở cuối: 2, thêm -1: 4
tổng im lặng thiếu một dòng: 12
```

1. **Ép kiểu sau khi đã tràn.** `(long) (a * b)` ép một con số đã sai.
2. **`split(",")` bỏ các cột trống ở cuối.** Dòng thiếu dữ liệu có số cột khác hẳn. Thêm tham số `-1`.
3. **`catch` rỗng.** Tổng thiếu một dòng mà không ai biết. Luôn đếm và báo.
4. **Một phương thức vừa đọc, vừa tính, vừa in.** Không thể kiểm tra riêng từng phần. Phương thức tính toán nên trả về giá trị; chỉ `main` in.

CSV thật còn có dấu phẩy nằm trong dấu nháy (`"Trà, sữa"`). `split` không xử lý được; dự án thật dùng thư viện đọc CSV.

# Tóm tắt

- Dữ liệu sai bị chặn ngay ở constructor của record.
- Phần thay đổi (đọc dòng thế nào, gom theo gì) thành tham số kiểu `Function`.
- Gom rồi lọc khác với lọc rồi gom.
- Dòng hỏng được giữ lại cùng lý do.

Bài tiếp theo: `032-maven`, để công cụ lo thư viện, biên dịch và test.
